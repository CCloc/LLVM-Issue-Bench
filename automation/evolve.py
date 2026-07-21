#!/usr/bin/env python3
"""Discover and stage LLVM issues from a newly completed release window.

This module deliberately uses only the Python standard library so it can run
in GitHub Actions without a mutable dependency installation step.
"""

from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import json
import os
import re
import shlex
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Iterable
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "automation" / "config.json"
STATE_PATH = ROOT / "automation" / "state.json"
WINDOWS_PATH = ROOT / "automation" / "windows"
TAG_RE = re.compile(r"^llvmorg-(\d+)\.1\.0$")
HISTORICAL_TAG_RE = re.compile(r"^llvmorg-(\d+)\.(?:0\.1|1\.0)$")
SHA_RE = re.compile(r"^[0-9a-f]{40}$")
SOURCE_SUFFIXES = {".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".inc", ".td"}
TEST_BINARY_SUFFIXES = {
    ".a",
    ".bc",
    ".bmp",
    ".gif",
    ".jpg",
    ".jpeg",
    ".o",
    ".pdf",
    ".png",
    ".so",
    ".wasm",
}
CLOSING_RE = re.compile(
    r"(?i)\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s*:?[ \t]*(?:"
    r"https://github\.com/llvm/llvm-project/issues/|"
    r"llvm/llvm-project#|GH-|#)(\d+)\b"
)
ISSUE_URL_RE = re.compile(
    r"https://github\.com/llvm/llvm-project/issues/(\d+)\b", re.IGNORECASE
)
RUN_RE = re.compile(r"\bRUN:\s*(.*)$")
HUNK_RE = re.compile(
    r"^@@\s+-(\d+)(?:,(\d+))?\s+\+(\d+)(?:,(\d+))?\s+@@(?:\s*(.*))?$"
)


def load_json(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(value, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def iso_datetime(value: str) -> dt.datetime:
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))


def tag_version(tag: str) -> int:
    match = HISTORICAL_TAG_RE.fullmatch(tag)
    if not match:
        raise ValueError(f"not an LLVM stable tag: {tag}")
    return int(match.group(1))


def window_slug(from_tag: str, to_tag: str) -> str:
    return f"{from_tag}--{to_tag}"


def append_github_output(values: dict[str, str]) -> None:
    output_path = os.environ.get("GITHUB_OUTPUT")
    if not output_path:
        return
    with open(output_path, "a", encoding="utf-8") as handle:
        for key, value in values.items():
            handle.write(f"{key}={value}\n")


class GitHubError(RuntimeError):
    """An actionable GitHub API failure."""


class GitHubClient:
    def __init__(self, owner: str, repo: str, token: str | None = None) -> None:
        self.owner = owner
        self.repo = repo
        self.api_root = "https://api.github.com"
        self.token = token or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        self._cache: dict[tuple[str, str], Any] = {}
        self._last_search_request = 0.0

    def request(
        self,
        path: str,
        *,
        accept: str = "application/vnd.github+json",
        raw: bool = False,
        use_cache: bool = True,
    ) -> Any:
        url = path if path.startswith("https://") else f"{self.api_root}{path}"
        cache_key = (url, accept)
        if use_cache and cache_key in self._cache:
            return self._cache[cache_key]

        headers = {
            "Accept": accept,
            "User-Agent": "llvm-issue-bench-evolution",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if self.token and url.startswith(self.api_root):
            headers["Authorization"] = f"Bearer {self.token}"
        request = urllib.request.Request(url, headers=headers)
        last_error: Exception | None = None
        for attempt in range(4):
            try:
                with urllib.request.urlopen(request, timeout=60) as response:
                    payload = response.read()
                    result = payload if raw else json.loads(payload)
                    if use_cache:
                        self._cache[cache_key] = result
                    return result
            except urllib.error.HTTPError as error:
                last_error = error
                body = error.read().decode("utf-8", errors="replace")
                retryable = error.code in {429, 500, 502, 503, 504}
                if error.code == 403 and error.headers.get("X-RateLimit-Remaining") == "0":
                    reset = error.headers.get("X-RateLimit-Reset", "unknown")
                    raise GitHubError(
                        f"GitHub API rate limit exhausted (reset epoch: {reset}); "
                        "run with GITHUB_TOKEN or retry after reset"
                    ) from error
                if not retryable or attempt == 3:
                    try:
                        message = json.loads(body).get("message", body)
                    except json.JSONDecodeError:
                        message = body
                    raise GitHubError(f"GitHub API returned HTTP {error.code}: {message}") from error
            except (TimeoutError, urllib.error.URLError) as error:
                last_error = error
                if attempt == 3:
                    break
            time.sleep(2**attempt)
        raise GitHubError(f"GitHub API request failed: {last_error}")

    def paginated(self, path: str, *, max_pages: int | None = None) -> list[dict[str, Any]]:
        separator = "&" if "?" in path else "?"
        page = 1
        results: list[dict[str, Any]] = []
        while max_pages is None or page <= max_pages:
            batch = self.request(f"{path}{separator}per_page=100&page={page}")
            if not isinstance(batch, list):
                raise GitHubError(f"expected a list from paginated endpoint {path}")
            results.extend(batch)
            if len(batch) < 100:
                break
            page += 1
        return results

    def stable_tags(self) -> list[dict[str, str]]:
        tags = self.paginated(f"/repos/{self.owner}/{self.repo}/tags", max_pages=3)
        stable = [
            {"name": item["name"], "sha": item["commit"]["sha"]}
            for item in tags
            if TAG_RE.fullmatch(item["name"])
        ]
        return sorted(stable, key=lambda item: tag_version(item["name"]))

    def commit(self, ref: str) -> dict[str, Any]:
        encoded = urllib.parse.quote(ref, safe="")
        return self.request(f"/repos/{self.owner}/{self.repo}/commits/{encoded}")

    def commit_diff(self, sha: str) -> str:
        payload = self.request(
            f"/repos/{self.owner}/{self.repo}/commits/{sha}",
            accept="application/vnd.github.diff",
            raw=True,
        )
        return payload.decode("utf-8", errors="replace")

    def search_page(self, query: str, page: int = 1) -> dict[str, Any]:
        # Authenticated GitHub search is limited to 30 requests/minute. Keep a
        # little margin so large, recursively split windows complete reliably.
        elapsed = time.monotonic() - self._last_search_request
        if self._last_search_request and elapsed < 2.1:
            time.sleep(2.1 - elapsed)
        encoded = urllib.parse.quote(query)
        result = self.request(f"/search/issues?q={encoded}&per_page=100&page={page}")
        self._last_search_request = time.monotonic()
        return result

    def search_merged_prs(
        self, labels: list[str], start: dt.date, end: dt.date
    ) -> list[dict[str, Any]]:
        label_query = "label:" + ",".join(f'"{label}"' for label in labels)
        query = (
            f"repo:{self.owner}/{self.repo} is:pr is:merged base:main "
            f"merged:{start.isoformat()}..{end.isoformat()} {label_query}"
        )
        first = self.search_page(query)
        total = int(first.get("total_count", 0))
        if total > 1000:
            if start >= end:
                raise GitHubError(
                    f"search has {total} results on {start}; GitHub exposes only 1000. "
                    "Narrow the labels in automation/config.json."
                )
            midpoint = start + (end - start) // 2
            left = self.search_merged_prs(labels, start, midpoint)
            right = self.search_merged_prs(labels, midpoint + dt.timedelta(days=1), end)
            return deduplicate(left + right, key=lambda item: str(item["number"]))

        items = list(first.get("items", []))
        for page in range(2, (total + 99) // 100 + 1):
            items.extend(self.search_page(query, page).get("items", []))
        return deduplicate(items, key=lambda item: str(item["number"]))

    def pull_request(self, number: int) -> dict[str, Any]:
        return self.request(f"/repos/{self.owner}/{self.repo}/pulls/{number}")

    def pull_files(self, number: int) -> list[dict[str, Any]]:
        return self.paginated(f"/repos/{self.owner}/{self.repo}/pulls/{number}/files")

    def issue(self, number: int) -> dict[str, Any]:
        return self.request(f"/repos/{self.owner}/{self.repo}/issues/{number}")

    def issue_comments(self, number: int) -> list[dict[str, Any]]:
        return self.paginated(f"/repos/{self.owner}/{self.repo}/issues/{number}/comments")

    def labels(self) -> list[str]:
        return [
            item["name"]
            for item in self.paginated(f"/repos/{self.owner}/{self.repo}/labels")
        ]

    def file_at_commit(self, path: str, sha: str) -> str:
        encoded_path = urllib.parse.quote(path, safe="/")
        response = self.request(
            f"/repos/{self.owner}/{self.repo}/contents/{encoded_path}?ref={sha}"
        )
        if response.get("encoding") != "base64":
            raise GitHubError(f"unsupported contents encoding for {path}: {response.get('encoding')}")
        return base64.b64decode(response["content"]).decode("utf-8", errors="replace")


def deduplicate(items: Iterable[Any], key: Any) -> list[Any]:
    seen: set[str] = set()
    result = []
    for item in items:
        value = key(item)
        if value not in seen:
            seen.add(value)
            result.append(item)
    return result


def linked_issue_numbers(text: str | None) -> list[int]:
    if not text:
        return []
    closing = [int(value) for value in CLOSING_RE.findall(text)]
    if closing:
        return list(dict.fromkeys(closing))
    # A direct issue URL is weaker evidence, but retain it for manual review.
    return list(dict.fromkeys(int(value) for value in ISSUE_URL_RE.findall(text)))


def closing_issue_numbers(text: str | None) -> list[int]:
    if not text:
        return []
    return list(dict.fromkeys(int(value) for value in CLOSING_RE.findall(text)))


def label_names(item: dict[str, Any]) -> list[str]:
    return [label["name"] for label in item.get("labels", [])]


def has_reproducer(issue: dict[str, Any], comments: list[dict[str, Any]]) -> bool:
    text = "\n".join(
        [issue.get("body") or ""] + [comment.get("body") or "" for comment in comments]
    ).lower()
    if "```" in text or "godbolt.org/" in text or "alive2.llvm.org/" in text:
        return True
    if re.search(r"\b(?:reproducer|repro(?:duce|ducing|ducible)?)\b", text):
        return bool(
            re.search(r"(?:\bopt\b|\bclang(?:\+\+)?\b|--analyze|stack (?:dump|trace)|\.ll\b)", text)
        )
    return False


def is_source_file(path: str) -> bool:
    return Path(path).suffix.lower() in SOURCE_SUFFIXES


def is_test_file(path: str) -> bool:
    return Path(path).suffix.lower() not in TEST_BINARY_SUFFIXES


def paths_with_prefixes(
    files: list[dict[str, Any]], prefixes: list[str], *, tests: bool = False
) -> list[dict[str, Any]]:
    predicate = is_test_file if tests else is_source_file
    return [
        item
        for item in files
        if item.get("status") != "removed"
        and any(item["filename"].startswith(prefix) for prefix in prefixes)
        and predicate(item["filename"])
    ]


def lit_commands(body: str) -> list[str]:
    commands: list[str] = []
    pending = ""
    for line in body.splitlines():
        match = RUN_RE.search(line)
        if not match:
            continue
        fragment = match.group(1).strip()
        if pending:
            fragment = f"{pending} {fragment}"
        if fragment.endswith("\\"):
            pending = fragment[:-1].rstrip()
        else:
            commands.append(fragment)
            pending = ""
    if pending:
        commands.append(pending)
    return commands


def hunk_metadata(files: list[dict[str, Any]]) -> tuple[dict[str, list[list[int]]], dict[str, list[str]]]:
    locations: dict[str, list[list[int]]] = {}
    functions: dict[str, list[str]] = {}
    for item in files:
        path = item["filename"]
        file_ranges: list[list[int]] = []
        contexts: list[str] = []
        for line in (item.get("patch") or "").splitlines():
            match = HUNK_RE.match(line)
            if not match:
                continue
            start = int(match.group(1))
            count = int(match.group(2) or "1")
            file_ranges.append([start, start + max(count, 1) - 1])
            name = function_name(match.group(5) or "")
            if name:
                contexts.append(name)
        locations[path] = deduplicate(file_ranges, key=lambda value: f"{value[0]}:{value[1]}")
        functions[path] = list(dict.fromkeys(contexts))
    return locations, functions


def commit_diff_files(diff: str) -> list[dict[str, Any]]:
    """Split a commit diff into file records keyed to paths at the base commit."""
    records: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    section: list[str] = []

    def finish() -> None:
        if current is None:
            return
        old_path = current["old_filename"]
        current["filename"] = (
            current["new_filename"] if old_path == "/dev/null" else old_path
        )
        current["patch"] = "\n".join(section)
        records.append(current)

    for line in diff.splitlines():
        if line.startswith("diff --git "):
            finish()
            section = [line]
            try:
                parts = shlex.split(line)
            except ValueError:
                current = None
                continue
            if len(parts) != 4 or not parts[2].startswith("a/") or not parts[3].startswith("b/"):
                current = None
                continue
            current = {
                "old_filename": parts[2][2:],
                "new_filename": parts[3][2:],
            }
        elif current is not None:
            section.append(line)
            if line.startswith("--- "):
                old_path = line[4:]
                current["old_filename"] = (
                    old_path[2:] if old_path.startswith("a/") else old_path
                )
            elif line.startswith("+++ "):
                new_path = line[4:]
                current["new_filename"] = (
                    new_path[2:] if new_path.startswith("b/") else new_path
                )
    finish()
    return records


def function_name(context: str) -> str:
    context = context.strip()
    if not context:
        return ""
    before_paren = context.split("(", 1)[0]
    candidates = re.findall(r"(?:[A-Za-z_~][\w~]*::)*[A-Za-z_~][\w~]*", before_paren)
    ignored = {"if", "for", "switch", "while", "return", "class", "struct", "namespace"}
    for candidate in reversed(candidates):
        short = candidate.rsplit("::", 1)[-1]
        if short not in ignored:
            return short
    return ""


def difficulty(production_files: list[dict[str, Any]]) -> dict[str, Any]:
    _, functions = hunk_metadata(production_files)
    names = {name for values in functions.values() for name in values}
    single_file = len(production_files) == 1
    single_func = single_file and len(names) == 1
    level = "easy" if single_func else "medium" if single_file else "hard"
    return {
        "is_single_file_fix": single_file,
        "is_single_func_fix": single_func,
        "difficulty": level,
    }


def classify_bug(family: str, issue: dict[str, Any]) -> str:
    labels = {name.lower() for name in label_names(issue)}
    text = f"{issue.get('title', '')}\n{issue.get('body', '')}".lower()
    if family == "clang-tidy":
        return "diagnostic"
    if "miscompilation" in labels or "miscompil" in text or "wrong code" in text:
        return "miscompilation"
    if "crash" in labels or "crash-on-valid" in labels or re.search(r"\b(?:crash|assertion)\b", text):
        return "crash"
    if family == "bolt":
        return "correctness"
    return "diagnostic"


def issue_record(issue: dict[str, Any], comments: list[dict[str, Any]]) -> dict[str, Any]:
    user = issue.get("user") or {}
    return {
        "author": user.get("login") or "unknown",
        "body": issue.get("body") or "",
        "comments": [
            {
                "author": (comment.get("user") or {}).get("login") or "unknown",
                "body": comment.get("body") or "",
            }
            for comment in comments
        ],
        "labels": label_names(issue),
        "title": issue.get("title") or "",
    }


def render_patch(commit: dict[str, Any], diff: str) -> str:
    metadata = commit["commit"]
    author = metadata.get("author") or {}
    name = author.get("name") or "unknown"
    email = author.get("email") or "unknown"
    date = author.get("date") or "unknown"
    message = metadata.get("message") or ""
    indented = "\n".join(f"    {line}" if line else "" for line in message.splitlines())
    return f"commit {commit['sha']}\nAuthor: {name} <{email}>\nDate:   {date}\n\n{indented}\n\n{diff}"


def existing_bug_ids() -> set[str]:
    result: set[str] = set()
    for directory in (ROOT / "frontend" / "clang-tidy", ROOT / "frontend" / "csa", ROOT / "middle", ROOT / "bolt"):
        for path in directory.glob("*.json"):
            try:
                result.add(str(load_json(path).get("bug_id")))
            except (OSError, json.JSONDecodeError):
                continue
    return result


def case_filename(issue_number: int, fix_sha: str, occupied: set[str]) -> str:
    plain = f"{issue_number}.json"
    if plain not in occupied:
        occupied.add(plain)
        return plain
    fallback = f"{issue_number}-{fix_sha[:12]}.json"
    occupied.add(fallback)
    return fallback


def build_case(
    *,
    family: str,
    family_config: dict[str, Any],
    issue: dict[str, Any],
    comments: list[dict[str, Any]],
    pr: dict[str, Any],
    commit: dict[str, Any],
    diff: str,
    production_files: list[dict[str, Any]],
    test_payloads: list[tuple[dict[str, Any], str]],
    from_tag: str,
    to_tag: str,
) -> dict[str, Any]:
    production_paths = {
        path
        for item in production_files
        for path in (item.get("filename"), item.get("previous_filename"))
        if path
    }
    commit_production_files = [
        item
        for item in commit_diff_files(diff)
        if item["old_filename"] in production_paths or item["new_filename"] in production_paths
    ]
    if not commit_production_files:
        raise ValueError("fix commit diff contains no target-family production source change")
    locations, functions = hunk_metadata(commit_production_files)
    tests = []
    has_runnable_test = False
    for test_file, body in test_payloads:
        commands = lit_commands(body)
        has_runnable_test = has_runnable_test or bool(commands)
        tests.append(
            {
                "commands": commands,
                "file": test_file["filename"],
                "tests": [{"test_body": body, "test_name": "<module>"}],
            }
        )
    if not has_runnable_test:
        raise ValueError("no usable lit RUN commands in changed tests")

    parents = commit.get("parents", [])
    if not parents:
        raise ValueError(f"fix commit {commit.get('sha')} has no parent")
    components = sorted({Path(item["filename"]).stem for item in commit_production_files})
    return {
        "base_commit": parents[0]["sha"],
        "bug_id": str(issue["number"]),
        "bug_type": classify_bug(family, issue),
        "hints": {
            "bug_location_funcname": functions,
            "bug_location_lineno": locations,
            "components": components,
            "fix_commit": commit["sha"],
        },
        "issue": issue_record(issue, comments),
        "issue_url": issue["html_url"],
        "knowledge_cutoff": pr["merged_at"],
        "lit_test_dir": sorted({str(Path(item["filename"]).parent) for item, _ in test_payloads}),
        "tag_window": {
            "from_label": str(tag_version(from_tag)),
            "to_label": str(tag_version(to_tag)),
            "from_tag": from_tag,
            "to_tag": to_tag,
        },
        "patch": render_patch(commit, diff),
        "properties": difficulty(commit_production_files),
        "tests": tests,
        "verified": False,
    }


def release_window(
    client: GitHubClient, from_tag: str, to_tag: str
) -> tuple[dict[str, Any], dict[str, Any]]:
    if tag_version(to_tag) != tag_version(from_tag) + 1:
        raise ValueError(f"release window must be consecutive: {from_tag} -> {to_tag}")
    from_commit = client.commit(from_tag)
    to_commit = client.commit(to_tag)
    return from_commit, to_commit


def validate_config_labels(config: dict[str, Any], client: GitHubClient) -> None:
    upstream = {label.casefold(): label for label in client.labels()}
    configured = {
        label
        for family in config["families"].values()
        for label in family["labels"]
    }
    missing = sorted(label for label in configured if label.casefold() not in upstream)
    if missing:
        raise ValueError(
            "configured labels do not exist upstream: " + ", ".join(missing)
        )


def collect(config: dict[str, Any], client: GitHubClient, from_tag: str, to_tag: str) -> Path:
    validate_config_labels(config, client)
    from_commit, to_commit = release_window(client, from_tag, to_tag)
    from_date_time = iso_datetime(from_commit["commit"]["committer"]["date"])
    to_date_time = iso_datetime(to_commit["commit"]["committer"]["date"])
    if from_date_time >= to_date_time:
        raise ValueError("release tag timestamps are not increasing")

    output = WINDOWS_PATH / window_slug(from_tag, to_tag)
    if output.exists():
        raise FileExistsError(f"window output already exists: {output.relative_to(ROOT)}")

    limits = config["limits"]
    known_ids = existing_bug_ids()
    occupied: dict[str, set[str]] = {}
    findings: list[dict[str, Any]] = []
    generated = 0

    for family, family_config in config["families"].items():
        print(f"Searching merged PRs for {family}...", flush=True)
        search_items = client.search_merged_prs(
            family_config["labels"], from_date_time.date(), to_date_time.date()
        )
        for item in search_items:
            pr_number = int(item["number"])
            issue_numbers = linked_issue_numbers(item.get("body"))
            closing_numbers = set(closing_issue_numbers(item.get("body")))
            base_finding = {
                "family": family,
                "pull_request": pr_number,
                "pull_request_url": item["html_url"],
                "title": item.get("title") or "",
            }
            if not issue_numbers:
                findings.append({**base_finding, "status": "excluded", "reasons": ["no linked fixing issue"]})
                continue
            if not closing_numbers:
                findings.extend(
                    {
                        **base_finding,
                        "issue": issue_number,
                        "status": "needs_linkage_review",
                        "reasons": ["issue URL is referenced without an explicit closing relationship"],
                    }
                    for issue_number in issue_numbers
                )
                continue

            pr = client.pull_request(pr_number)
            merged_at = pr.get("merged_at")
            if not merged_at:
                findings.append(
                    {
                        **base_finding,
                        "status": "excluded",
                        "reasons": ["pull request is no longer merged"],
                    }
                )
                continue
            if (pr.get("base") or {}).get("ref") != "main":
                findings.append(
                    {
                        **base_finding,
                        "status": "excluded",
                        "reasons": ["pull request was not merged into main"],
                    }
                )
                continue
            merged_time = iso_datetime(merged_at)
            if not from_date_time < merged_time <= to_date_time:
                findings.append(
                    {
                        **base_finding,
                        "status": "excluded",
                        "reasons": ["merged outside the tag timestamp window"],
                    }
                )
                continue
            if int(pr.get("changed_files", 0)) > int(limits["max_changed_files"]):
                findings.append(
                    {
                        **base_finding,
                        "status": "excluded",
                        "reasons": [f"more than {limits['max_changed_files']} changed files"],
                    }
                )
                continue

            files = client.pull_files(pr_number)
            production_files = paths_with_prefixes(files, family_config["production_prefixes"])
            test_files = paths_with_prefixes(files, family_config["test_prefixes"], tests=True)
            structural_reasons = []
            if not production_files:
                structural_reasons.append("no target-family production source change")
            if not test_files:
                structural_reasons.append("no changed lit test")
            if len(production_files) > int(limits["max_production_files"]):
                structural_reasons.append(
                    f"more than {limits['max_production_files']} production files"
                )
            changed_lines = int(pr.get("additions", 0)) + int(pr.get("deletions", 0))
            if changed_lines > int(limits["max_changed_lines"]):
                structural_reasons.append(f"more than {limits['max_changed_lines']} changed lines")

            for issue_number in issue_numbers:
                finding = {**base_finding, "issue": issue_number}
                if str(issue_number) in known_ids:
                    findings.append(
                        {**finding, "status": "excluded", "reasons": ["issue already in benchmark"]}
                    )
                    continue
                issue = client.issue(issue_number)
                if "pull_request" in issue:
                    findings.append(
                        {**finding, "status": "excluded", "reasons": ["linked number is a pull request"]}
                    )
                    continue
                comments = client.issue_comments(issue_number)
                reasons = list(structural_reasons)
                reproducer = has_reproducer(issue, comments)
                if not reproducer:
                    reasons.append("no concrete reproducer signal")
                if reasons:
                    status = (
                        "needs_manual_reproducer"
                        if reasons == ["no concrete reproducer signal"]
                        else "excluded"
                    )
                    findings.append({**finding, "status": status, "reasons": reasons})
                    continue

                test_payloads = []
                test_error = ""
                for test_file in test_files:
                    try:
                        body = client.file_at_commit(test_file["filename"], pr["merge_commit_sha"])
                    except GitHubError as error:
                        test_error = str(error)
                        break
                    if len(body.encode("utf-8")) > int(limits["max_test_bytes"]):
                        test_error = f"test file exceeds {limits['max_test_bytes']} bytes"
                        break
                    test_payloads.append((test_file, body))
                if test_error or not any(lit_commands(body) for _, body in test_payloads):
                    findings.append(
                        {
                            **finding,
                            "status": "excluded",
                            "reasons": [test_error or "changed tests contain no lit RUN commands"],
                        }
                    )
                    continue

                commit = client.commit(pr["merge_commit_sha"])
                diff = client.commit_diff(pr["merge_commit_sha"])
                try:
                    case = build_case(
                        family=family,
                        family_config=family_config,
                        issue=issue,
                        comments=comments,
                        pr=pr,
                        commit=commit,
                        diff=diff,
                        production_files=production_files,
                        test_payloads=test_payloads,
                        from_tag=from_tag,
                        to_tag=to_tag,
                    )
                except ValueError as error:
                    findings.append({**finding, "status": "excluded", "reasons": [str(error)]})
                    continue
                destination = family_config["destination"]
                names = occupied.setdefault(destination, set())
                filename = case_filename(issue_number, commit["sha"], names)
                case["bug_id"] = Path(filename).stem
                relative_path = Path("drafts") / destination / filename
                write_json(output / relative_path, case)
                generated += 1
                findings.append(
                    {
                        **finding,
                        "status": "ready_for_reproduction",
                        "reasons": [],
                        "draft": relative_path.as_posix(),
                    }
                )

    status_counts: dict[str, int] = {}
    family_counts: dict[str, int] = {}
    for finding in findings:
        status_counts[finding["status"]] = status_counts.get(finding["status"], 0) + 1
        if finding["status"] == "ready_for_reproduction":
            family_counts[finding["family"]] = family_counts.get(finding["family"], 0) + 1
    manifest = {
        "schema_version": 1,
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z"),
        "window": {
            "from_tag": from_tag,
            "from_sha": from_commit["sha"],
            "from_date": from_commit["commit"]["committer"]["date"],
            "to_tag": to_tag,
            "to_sha": to_commit["sha"],
            "to_date": to_commit["commit"]["committer"]["date"],
        },
        "config_sha256": hashlib.sha256(CONFIG_PATH.read_bytes()).hexdigest(),
        "summary": {
            "draft_cases": generated,
            "by_family": family_counts,
            "by_status": status_counts,
        },
        "findings": findings,
    }
    write_json(output / "manifest.json", manifest)
    (output / "REPORT.md").write_text(render_report(manifest), encoding="utf-8")

    state = load_json(STATE_PATH)
    state["last_processed_tag"] = to_tag
    write_json(STATE_PATH, state)
    print(f"Generated {generated} draft cases in {output.relative_to(ROOT)}")
    return output


def render_report(manifest: dict[str, Any]) -> str:
    window = manifest["window"]
    summary = manifest["summary"]
    lines = [
        f"# LLVM-Issue-Bench evolution: `{window['from_tag']}` → `{window['to_tag']}`",
        "",
        "This report is generated. Draft cases are **not benchmark members** until their tests",
        "are shown to fail at `base_commit`, pass at `hints.fix_commit`, and pass review.",
        "",
        "## Summary",
        "",
        f"- Draft cases ready for reproduction: **{summary['draft_cases']}**",
    ]
    for family, count in sorted(summary["by_family"].items()):
        lines.append(f"- {family}: **{count}**")
    lines.extend(["", "## Findings", "", "| Family | PR | Issue | Status | Reason / draft |", "| --- | ---: | ---: | --- | --- |"])
    for finding in manifest["findings"]:
        pr = f"[#{finding['pull_request']}]({finding['pull_request_url']})"
        issue = f"#{finding['issue']}" if finding.get("issue") else "—"
        detail = finding.get("draft") or "; ".join(finding.get("reasons", [])) or "—"
        detail = detail.replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {finding['family']} | {pr} | {issue} | {finding['status']} | {detail} |")
    lines.extend(
        [
            "",
            "## Promotion checklist",
            "",
            "For each `ready_for_reproduction` draft:",
            "",
            "- [ ] Build the required LLVM projects at `base_commit`.",
            "- [ ] Install the draft test payload and confirm the failure is task-relevant.",
            "- [ ] Apply/check out `hints.fix_commit` and confirm the same test passes.",
            "- [ ] Confirm the issue is a bounded bug fix, not a feature or broad refactor.",
            "- [ ] Review bug type, hints, test isolation, and agent-visible information.",
            "- [ ] Set `verified` to `true`, move the JSON to its family destination, and run validation.",
            "",
        ]
    )
    return "\n".join(lines)


def validation_errors(path: Path, case: dict[str, Any], *, draft: bool) -> list[str]:
    errors: list[str] = []
    required = {
        "base_commit",
        "bug_id",
        "bug_type",
        "hints",
        "issue",
        "issue_url",
        "knowledge_cutoff",
        "lit_test_dir",
        "patch",
        "properties",
        "tests",
        "verified",
    }
    missing = sorted(required - case.keys())
    if missing:
        errors.append(f"missing fields: {', '.join(missing)}")
        return errors
    if not SHA_RE.fullmatch(str(case["base_commit"])):
        errors.append("base_commit must be a full 40-character lowercase SHA")
    fix_commit = (case.get("hints") or {}).get("fix_commit", "")
    if not SHA_RE.fullmatch(str(fix_commit)):
        errors.append("hints.fix_commit must be a full 40-character lowercase SHA")
    bug_id = case["bug_id"]
    if not isinstance(bug_id, str) or not re.fullmatch(r"\d+(?:-[0-9a-f]{12})?", bug_id):
        errors.append("bug_id must be numeric, optionally followed by a 12-character SHA suffix")
    if draft:
        issue_number = bug_id.split("-", 1)[0]
        if not str(case["issue_url"]).endswith(f"/issues/{issue_number}"):
            errors.append("draft issue_url does not match bug_id")
    try:
        iso_datetime(case["knowledge_cutoff"])
    except (TypeError, ValueError):
        errors.append("knowledge_cutoff must be an ISO 8601 timestamp")
    properties = case.get("properties") or {}
    expected = (
        "easy"
        if properties.get("is_single_func_fix")
        else "medium"
        if properties.get("is_single_file_fix")
        else "hard"
    )
    if properties.get("difficulty") != expected:
        errors.append(f"properties.difficulty must be {expected} for its fix flags")
    tests = case.get("tests")
    if not isinstance(tests, list) or not tests:
        errors.append("tests must be a non-empty list")
    else:
        for index, test in enumerate(tests):
            if not test.get("file") or not isinstance(test.get("commands"), list):
                errors.append(f"tests[{index}] requires file and a commands list")
            bodies = test.get("tests")
            if not isinstance(bodies, list) or not bodies or not all(item.get("test_body") for item in bodies):
                errors.append(f"tests[{index}].tests requires non-empty test bodies")
        if draft and not any(test.get("commands") for test in tests):
            errors.append("draft tests require at least one runnable commands list")
    if draft and case["verified"] is not False:
        errors.append("staged drafts must have verified=false")
    if not draft and case["verified"] is not True:
        errors.append("canonical benchmark cases must have verified=true")
    tag_window = case.get("tag_window")
    if tag_window:
        try:
            if tag_version(tag_window["to_tag"]) != tag_version(tag_window["from_tag"]) + 1:
                errors.append("tag_window tags must be consecutive stable releases")
        except (KeyError, ValueError):
            errors.append("tag_window contains invalid stable tags")
    return [f"{path.relative_to(ROOT)}: {error}" for error in errors]


def validate(include_drafts: bool) -> int:
    canonical = [
        ROOT / "frontend" / "clang-tidy",
        ROOT / "frontend" / "csa",
        ROOT / "middle",
        ROOT / "bolt",
    ]
    paths = [path for directory in canonical for path in directory.glob("*.json")]
    if include_drafts and WINDOWS_PATH.exists():
        paths.extend(WINDOWS_PATH.glob("*/drafts/**/*.json"))
    errors: list[str] = []
    seen_paths: set[tuple[str, str]] = set()
    for path in sorted(paths):
        try:
            case = load_json(path)
        except (OSError, json.JSONDecodeError) as error:
            errors.append(f"{path.relative_to(ROOT)}: invalid JSON: {error}")
            continue
        draft = "drafts" in path.parts
        errors.extend(validation_errors(path, case, draft=draft))
        if not draft:
            family = path.parent.relative_to(ROOT).as_posix()
            key = (family, path.name)
            if key in seen_paths:
                errors.append(f"{path.relative_to(ROOT)}: duplicate canonical filename")
            seen_paths.add(key)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated {len(paths)} benchmark records ({'including' if include_drafts else 'excluding'} drafts).")
    return 0


def smoke(
    config: dict[str, Any],
    client: GitHubClient,
    *,
    from_tag: str,
    to_tag: str,
    family: str,
    pull_request: int,
    issue_number: int,
) -> int:
    """Reconstruct one known case from live GitHub data without writing files."""
    if family not in config["families"]:
        raise ValueError(f"unknown family: {family}")
    validate_config_labels(config, client)
    from_commit, to_commit = release_window(client, from_tag, to_tag)
    from_time = iso_datetime(from_commit["commit"]["committer"]["date"])
    to_time = iso_datetime(to_commit["commit"]["committer"]["date"])

    pr = client.pull_request(pull_request)
    merged_at = pr.get("merged_at")
    if not merged_at:
        raise ValueError(f"pull request #{pull_request} is not merged")
    merged_time = iso_datetime(merged_at)
    if not from_time < merged_time <= to_time:
        raise ValueError(f"pull request #{pull_request} is outside the requested tag window")
    if (pr.get("base") or {}).get("ref") != "main":
        raise ValueError(f"pull request #{pull_request} was not merged into main")
    if issue_number not in closing_issue_numbers(pr.get("body")):
        raise ValueError(
            f"pull request #{pull_request} does not explicitly close issue #{issue_number}"
        )

    family_config = config["families"][family]
    same_day = client.search_merged_prs(
        family_config["labels"], merged_time.date(), merged_time.date()
    )
    if not any(int(item["number"]) == pull_request for item in same_day):
        raise ValueError(
            f"configured search policy did not rediscover pull request #{pull_request}"
        )

    files = client.pull_files(pull_request)
    production_files = paths_with_prefixes(files, family_config["production_prefixes"])
    test_files = paths_with_prefixes(files, family_config["test_prefixes"], tests=True)
    if not production_files or not test_files:
        raise ValueError("historical smoke case no longer matches configured source/test paths")

    issue = client.issue(issue_number)
    comments = client.issue_comments(issue_number)
    if not has_reproducer(issue, comments):
        raise ValueError(f"issue #{issue_number} no longer passes reproducer screening")

    test_payloads = [
        (item, client.file_at_commit(item["filename"], pr["merge_commit_sha"]))
        for item in test_files
    ]
    commit = client.commit(pr["merge_commit_sha"])
    diff = client.commit_diff(pr["merge_commit_sha"])
    case = build_case(
        family=family,
        family_config=family_config,
        issue=issue,
        comments=comments,
        pr=pr,
        commit=commit,
        diff=diff,
        production_files=production_files,
        test_payloads=test_payloads,
        from_tag=from_tag,
        to_tag=to_tag,
    )
    errors = validation_errors(ROOT / "automation" / "smoke-draft.json", case, draft=True)
    if errors:
        raise ValueError("live reconstructed case failed validation: " + "; ".join(errors))
    print(
        json.dumps(
            {
                "status": "ok",
                "window": window_slug(from_tag, to_tag),
                "family": family,
                "pull_request": pull_request,
                "issue": issue_number,
                "base_commit": case["base_commit"],
                "fix_commit": case["hints"]["fix_commit"],
                "test_files": len(case["tests"]),
            },
            indent=2,
        )
    )
    return 0


def detect(client: GitHubClient, current_tag: str, requested_to_tag: str | None = None) -> dict[str, str]:
    tags = client.stable_tags()
    by_name = {item["name"]: item for item in tags}
    if current_tag not in by_name:
        # The tags endpoint can eventually paginate old baselines out; the baseline is still valid.
        by_name[current_tag] = {"name": current_tag, "sha": ""}
    if requested_to_tag:
        target = requested_to_tag
        if target not in by_name:
            raise ValueError(f"requested tag does not exist upstream: {target}")
        if tag_version(target) != tag_version(current_tag) + 1:
            raise ValueError(f"requested tag is not consecutive after {current_tag}: {target}")
    else:
        newer = [item["name"] for item in tags if tag_version(item["name"]) > tag_version(current_tag)]
        target = min(newer, key=tag_version) if newer else ""
    result = {
        "release_found": "true" if target else "false",
        "from_tag": current_tag,
        "to_tag": target,
        "window": window_slug(current_tag, target) if target else "",
        "branch": f"automation/{window_slug(current_tag, target)}" if target else "",
    }
    append_github_output(result)
    return result


def make_client(config: dict[str, Any]) -> GitHubClient:
    return GitHubClient(config["upstream"]["owner"], config["upstream"]["repo"])


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    detect_parser = subparsers.add_parser("detect", help="detect the next stable LLVM tag")
    detect_parser.add_argument("--from-tag", help="override automation/state.json baseline")
    detect_parser.add_argument("--to-tag", help="require this upstream stable tag")
    collect_parser = subparsers.add_parser("collect", help="collect and stage a release window")
    collect_parser.add_argument("--from-tag", required=True)
    collect_parser.add_argument("--to-tag", required=True)
    validate_parser = subparsers.add_parser("validate", help="validate benchmark JSON records")
    validate_parser.add_argument("--include-drafts", action="store_true")
    smoke_parser = subparsers.add_parser(
        "smoke", help="reconstruct one historical case from live upstream data"
    )
    smoke_parser.add_argument("--from-tag", required=True)
    smoke_parser.add_argument("--to-tag", required=True)
    smoke_parser.add_argument("--family", required=True)
    smoke_parser.add_argument("--pull-request", required=True, type=int)
    smoke_parser.add_argument("--issue", required=True, type=int)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.command == "validate":
        return validate(args.include_drafts)
    config = load_json(CONFIG_PATH)
    client = make_client(config)
    if args.command == "smoke":
        return smoke(
            config,
            client,
            from_tag=args.from_tag,
            to_tag=args.to_tag,
            family=args.family,
            pull_request=args.pull_request,
            issue_number=args.issue,
        )
    if args.command == "detect":
        state = load_json(STATE_PATH)
        result = detect(client, args.from_tag or state["last_processed_tag"], args.to_tag)
        print(json.dumps(result, indent=2))
        return 0
    if args.command == "collect":
        output = collect(config, client, args.from_tag, args.to_tag)
        append_github_output({"output": output.relative_to(ROOT).as_posix()})
        return 0
    return 2


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (FileExistsError, GitHubError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        raise SystemExit(1) from error
