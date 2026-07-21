import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from automation import evolve


class EvolutionHelpersTest(unittest.TestCase):
    def test_tag_version_accepts_historical_and_current_stable_tags(self) -> None:
        self.assertEqual(evolve.tag_version("llvmorg-17.0.1"), 17)
        self.assertEqual(evolve.tag_version("llvmorg-23.1.0"), 23)
        with self.assertRaises(ValueError):
            evolve.tag_version("llvmorg-23.1.0-rc1")

    def test_linked_issue_numbers_prefers_closing_references(self) -> None:
        body = (
            "Background: https://github.com/llvm/llvm-project/issues/12\n"
            "Fixes #123 and resolves llvm/llvm-project#456."
        )
        self.assertEqual(evolve.linked_issue_numbers(body), [123, 456])

    def test_linked_issue_numbers_retains_direct_issue_as_review_evidence(self) -> None:
        body = "See https://github.com/llvm/llvm-project/issues/789"
        self.assertEqual(evolve.linked_issue_numbers(body), [789])
        self.assertEqual(evolve.closing_issue_numbers(body), [])

    def test_reproducer_can_come_from_a_comment(self) -> None:
        issue = {"body": "Fails on trunk"}
        comments = [{"body": "Reduced reproducer:\n```llvm\ndefine void @f() { ret void }\n```"}]
        self.assertTrue(evolve.has_reproducer(issue, comments))

    def test_lit_commands_join_continuations(self) -> None:
        body = (
            "; RUN: opt -passes=instcombine %s -S \\\n"
            "; RUN:   | FileCheck %s\n"
            "// RUN: not --crash clang %s\n"
        )
        self.assertEqual(
            evolve.lit_commands(body),
            ["opt -passes=instcombine %s -S | FileCheck %s", "not --crash clang %s"],
        )

    def test_hunk_metadata_and_difficulty_use_base_ranges(self) -> None:
        files = [
            {
                "filename": "llvm/lib/Transforms/Foo.cpp",
                "patch": "@@ -20,3 +20,4 @@ bool Foo::run(Function &F) {\n-old\n+new",
            }
        ]
        locations, functions = evolve.hunk_metadata(files)
        self.assertEqual(locations, {"llvm/lib/Transforms/Foo.cpp": [[20, 22]]})
        self.assertEqual(functions, {"llvm/lib/Transforms/Foo.cpp": ["run"]})
        self.assertEqual(
            evolve.difficulty(files),
            {
                "is_single_file_fix": True,
                "is_single_func_fix": True,
                "difficulty": "easy",
            },
        )

    def test_commit_diff_files_use_the_base_path_and_exact_commit_hunks(self) -> None:
        diff = (
            "diff --git a/llvm/lib/Transforms/Old.cpp b/llvm/lib/Transforms/New.cpp\n"
            "similarity index 95%\n"
            "rename from llvm/lib/Transforms/Old.cpp\n"
            "rename to llvm/lib/Transforms/New.cpp\n"
            "--- a/llvm/lib/Transforms/Old.cpp\n"
            "+++ b/llvm/lib/Transforms/New.cpp\n"
            "@@ -7,2 +7,2 @@ bool Old::run() {\n"
            "-old\n+new\n"
        )
        files = evolve.commit_diff_files(diff)
        self.assertEqual(files[0]["filename"], "llvm/lib/Transforms/Old.cpp")
        locations, functions = evolve.hunk_metadata(files)
        self.assertEqual(locations, {"llvm/lib/Transforms/Old.cpp": [[7, 8]]})
        self.assertEqual(functions, {"llvm/lib/Transforms/Old.cpp": ["run"]})

    def test_configured_labels_must_exist_upstream(self) -> None:
        class Client:
            @staticmethod
            def labels():
                return ["BOLT"]

        config = {"families": {"bolt": {"labels": ["BOLT", "missing"]}}}
        with self.assertRaisesRegex(ValueError, "missing"):
            evolve.validate_config_labels(config, Client())

    def test_case_filename_uses_fix_suffix_for_same_issue_collisions(self) -> None:
        occupied = set()
        self.assertEqual(evolve.case_filename(123, "a" * 40, occupied), "123.json")
        self.assertEqual(
            evolve.case_filename(123, "b" * 40, occupied),
            "123-bbbbbbbbbbbb.json",
        )

    def test_detect_waits_when_no_consecutive_stable_tag_exists(self) -> None:
        class Client:
            @staticmethod
            def stable_tags():
                return [
                    {"name": "llvmorg-21.1.0", "sha": "1" * 40},
                    {"name": "llvmorg-22.1.0", "sha": "2" * 40},
                ]

        with mock.patch.dict("os.environ", {"GITHUB_OUTPUT": ""}):
            result = evolve.detect(Client(), "llvmorg-22.1.0")
        self.assertEqual(result["release_found"], "false")

    def test_detect_selects_only_the_next_window(self) -> None:
        class Client:
            @staticmethod
            def stable_tags():
                return [
                    {"name": "llvmorg-22.1.0", "sha": "2" * 40},
                    {"name": "llvmorg-23.1.0", "sha": "3" * 40},
                    {"name": "llvmorg-24.1.0", "sha": "4" * 40},
                ]

        with mock.patch.dict("os.environ", {"GITHUB_OUTPUT": ""}):
            result = evolve.detect(Client(), "llvmorg-22.1.0")
        self.assertEqual(result["to_tag"], "llvmorg-23.1.0")
        self.assertEqual(
            result["branch"], "automation/llvmorg-22.1.0--llvmorg-23.1.0"
        )


class SearchTest(unittest.TestCase):
    def test_search_splits_ranges_over_githubs_thousand_result_limit(self) -> None:
        class Client(evolve.GitHubClient):
            def __init__(self) -> None:
                super().__init__("llvm", "llvm-project", token="test")
                self.queries = []

            def search_page(self, query: str, page: int = 1):
                self.queries.append((query, page))
                if "2026-01-01..2026-01-04" in query:
                    return {"total_count": 1001, "items": []}
                number = 1 if "2026-01-01..2026-01-02" in query else 2
                return {"total_count": 1, "items": [{"number": number}]}

        client = Client()
        results = client.search_merged_prs(
            ["BOLT"], dt.date(2026, 1, 1), dt.date(2026, 1, 4)
        )
        self.assertEqual([item["number"] for item in results], [1, 2])
        self.assertEqual(len(client.queries), 3)


class CollectionTest(unittest.TestCase):
    def test_collect_generates_an_unverified_draft_and_advances_staged_state(self) -> None:
        fix_sha = "f" * 40
        base_sha = "b" * 40

        class Client:
            @staticmethod
            def labels():
                return ["BOLT"]

            @staticmethod
            def commit(ref):
                if ref == "llvmorg-22.1.0":
                    return {
                        "sha": "2" * 40,
                        "commit": {"committer": {"date": "2026-02-24T08:00:00Z"}},
                    }
                if ref == "llvmorg-23.1.0":
                    return {
                        "sha": "3" * 40,
                        "commit": {"committer": {"date": "2026-08-25T08:00:00Z"}},
                    }
                self.assertEqual(ref, fix_sha)
                return {
                    "sha": fix_sha,
                    "parents": [{"sha": base_sha}],
                    "commit": {
                        "author": {
                            "name": "Fixer",
                            "email": "fixer@example.com",
                            "date": "2026-04-02T12:00:00Z",
                        },
                        "message": "[BOLT] Fix crash (#900001)",
                    },
                }

            @staticmethod
            def search_merged_prs(labels, start, end):
                return [
                    {
                        "number": 900002,
                        "html_url": "https://github.com/llvm/llvm-project/pull/900002",
                        "title": "[BOLT] Fix crash",
                        "body": "Fixes #900001",
                    },
                    {
                        "number": 900003,
                        "html_url": "https://github.com/llvm/llvm-project/pull/900003",
                        "title": "[BOLT] Boundary fix",
                        "body": "Fixes #900004",
                    },
                ]

            @staticmethod
            def pull_request(number):
                if number == 900003:
                    return {
                        "merged_at": "2026-02-24T08:00:00Z",
                        "merge_commit_sha": "e" * 40,
                        "changed_files": 2,
                        "additions": 5,
                        "deletions": 1,
                        "base": {"ref": "main"},
                    }
                return {
                    "merged_at": "2026-04-02T12:00:00Z",
                    "merge_commit_sha": fix_sha,
                    "changed_files": 2,
                    "additions": 5,
                    "deletions": 1,
                    "base": {"ref": "main"},
                }

            @staticmethod
            def pull_files(number):
                return [
                    {
                        "filename": "bolt/lib/Core/Foo.cpp",
                        "status": "modified",
                        "patch": "@@ -9 +9 @@ bool Foo::run() {",
                    },
                    {"filename": "bolt/test/Foo/fix.test", "status": "added"},
                    {"filename": "bolt/test/Foo/Inputs/config.h", "status": "added"},
                ]

            @staticmethod
            def issue(number):
                return {
                    "number": number,
                    "html_url": "https://github.com/llvm/llvm-project/issues/900001",
                    "title": "BOLT crashes on input",
                    "body": "Reproducer:\n```console\nllvm-bolt a.out\n```",
                    "user": {"login": "reporter"},
                    "labels": [{"name": "BOLT"}, {"name": "crash"}],
                }

            @staticmethod
            def issue_comments(number):
                return []

            @staticmethod
            def file_at_commit(path, sha):
                if path.endswith("config.h"):
                    return "#define FIXTURE 1\n"
                return "# RUN: llvm-bolt %p/Inputs/a.out -o %t\n"

            @staticmethod
            def commit_diff(sha):
                return (
                    "diff --git a/bolt/lib/Core/Foo.cpp b/bolt/lib/Core/Foo.cpp\n"
                    "--- a/bolt/lib/Core/Foo.cpp\n"
                    "+++ b/bolt/lib/Core/Foo.cpp\n"
                    "@@ -9,1 +9,1 @@ bool Foo::run() {\n-old\n+new\n"
                )

        config = {
            "limits": {
                "max_changed_files": 30,
                "max_production_files": 12,
                "max_changed_lines": 1500,
                "max_test_bytes": 262144,
            },
            "families": {
                "bolt": {
                    "destination": "bolt",
                    "labels": ["BOLT"],
                    "production_prefixes": ["bolt/lib/"],
                    "test_prefixes": ["bolt/test/"],
                }
            },
        }
        with tempfile.TemporaryDirectory(dir=evolve.ROOT) as temporary:
            temporary_path = Path(temporary)
            state_path = temporary_path / "state.json"
            state_path.write_text(
                json.dumps({"schema_version": 1, "last_processed_tag": "llvmorg-22.1.0"}),
                encoding="utf-8",
            )
            with (
                mock.patch.object(evolve, "WINDOWS_PATH", temporary_path / "windows"),
                mock.patch.object(evolve, "STATE_PATH", state_path),
            ):
                output = evolve.collect(
                    config, Client(), "llvmorg-22.1.0", "llvmorg-23.1.0"
                )
            case = json.loads(
                (output / "drafts" / "bolt" / "900001.json").read_text(encoding="utf-8")
            )
            self.assertEqual(case["base_commit"], base_sha)
            self.assertEqual(case["hints"]["fix_commit"], fix_sha)
            self.assertEqual(case["hints"]["bug_location_lineno"], {"bolt/lib/Core/Foo.cpp": [[9, 9]]})
            self.assertEqual(len(case["tests"]), 2)
            self.assertEqual(case["tests"][1]["commands"], [])
            self.assertFalse(case["verified"])
            self.assertEqual(
                evolve.validation_errors(
                    output / "drafts" / "bolt" / "900001.json", case, draft=True
                ),
                [],
            )
            state = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertEqual(state["last_processed_tag"], "llvmorg-23.1.0")
            manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
            boundary = next(
                finding
                for finding in manifest["findings"]
                if finding["pull_request"] == 900003
            )
            self.assertEqual(
                boundary["reasons"], ["merged outside the tag timestamp window"]
            )


if __name__ == "__main__":
    unittest.main()
