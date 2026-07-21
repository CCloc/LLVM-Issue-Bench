---
name: curating-benchmark-cases
description: Reviews, reproduces, classifies, and promotes LLVM-Issue-Bench cases. Use when assessing generated drafts, reconstructing lit tests, verifying fixes, editing case JSON, or protecting the public/private evaluation split.
---

# Curating benchmark cases

Promote only reproducible, issue-driven compiler bugs that preserve the
benchmark's contamination-aware evaluation contract.

## Admission criteria

A case needs all of the following:

- An upstream LLVM issue linked to the accepted fixing pull request.
- A concrete reproducer in the issue, comments, or accepted regression test.
- A task-relevant family label and production-code change.
- A reconstructed lit test that can run at the pinned buggy commit.
- A bounded repair suitable for one compiler-debugging session.
- Verified failure before the fix and success after the fix.

Reject feature requests, broad refactors, non-reproducible reports, fixes that
depend on unavailable infrastructure, and tests that cannot be reconstructed at
the pinned base commit. Do not mark a case verified because its patch and test
were merged together; execute it.

## Family ownership

| Family | Canonical directory | Production area | Typical tests |
| --- | --- | --- | --- |
| clang-tidy | `frontend/clang-tidy/` | `clang-tools-extra/clang-tidy/` | `clang-tools-extra/test/clang-tidy/` |
| CSA | `frontend/csa/` | `clang/{include,lib}/StaticAnalyzer/` | `clang/test/Analysis/` |
| Middle-end | `middle/` | `llvm/{include,lib}/{Analysis,IR,Transforms}/` | `llvm/test/{Analysis,Transforms}/` |
| BOLT | `bolt/` | `bolt/{include,lib,runtime,tools}/` | `bolt/test/` |

Use `diagnostic` for clang-tidy. Distinguish CSA crash from diagnostic cases,
middle-end crash from miscompilation cases, and BOLT crash from correctness
cases using the user-visible failure rather than patch wording alone.

## Reviewing a generated window

1. Read `automation/windows/<from>--<to>/manifest.json` and `REPORT.md`.
2. Start with `ready_for_reproduction` drafts. Keep excluded decisions visible;
   correct a heuristic only when evidence shows it is wrong.
3. Confirm the issue relationship, labels, reproducer, changed production files,
   changed tests, merge target, and bounded-fix limits against upstream.
4. Inspect the draft without changing `verified`.
5. Check that textual support files under `Inputs/` or similar test directories
   are included even when they have no `RUN:` directive.

Direct issue URLs without an explicit closing relationship require manual
linkage review. Release-branch backports do not create new cases.

## Reproduction protocol

Use a clean LLVM checkout or the companion Bencher harness. Do not test in a
working tree containing the accepted production fix.

1. Check out `base_commit` and configure only the projects and targets required
   by the case.
2. Install every `tests[].tests[].test_body` at its recorded `tests[].file`.
3. Run the recorded commands through lit or the matching LLVM test helper.
4. Confirm the test fails for the reported bug, not because of a missing tool,
   unsupported target, stale syntax, absent input, or environment failure.
5. Check out or apply `hints.fix_commit` without changing the test payload.
6. Rebuild affected targets and confirm the same test passes.
7. Run nearby upstream regression tests when the fix has meaningful subsystem
   blast radius.
8. Record enough evidence in the review or PR for another curator to repeat the
   result.

If the test does not isolate the bug at `base_commit`, reconstruct it without
including unrelated post-base test changes. Never alter expected output merely
to manufacture fail-before/pass-after behavior.

## Metadata audit

Before promotion, verify:

- `base_commit` is the buggy first parent of the archived fix commit.
- `knowledge_cutoff` is the public PR merge timestamp in UTC.
- `issue` preserves upstream title, body, author, comments, and labels.
- `patch` archives the accepted commit metadata and full unified diff.
- `hints.fix_commit` and localization ranges describe the archived fix.
- `lit_test_dir`, test paths, commands, bodies, and support files agree.
- `tag_window` contains consecutive exact stable tags.
- `properties.difficulty` follows fix structure:
  - easy: one function in one production file;
  - medium: multiple functions in one production file;
  - hard: multiple production files.

For collision cases, use `<issue>-<fix-sha-prefix>.json` and the matching
SHA-suffixed `bug_id`, following existing records.

## Public/private boundary

The archival JSON contains both agent-visible and oracle fields. Evaluation
must withhold:

- `patch`;
- `hints`;
- the upstream fix hash and recoverable prefixes.

Redact fix-hash prefixes from issue text and comments before exposing a task.
Do not copy accepted patch content, localization answers, or private test
expectations into agent-visible fields. A case passing repository validation
does not by itself prove that an evaluation harness applies this split.

## Promotion workflow

After successful reproduction and review:

1. Set `verified` to `true`.
2. Move the record from `automation/windows/.../drafts/<family>/` into its
   canonical family directory.
3. Leave the window manifest and report as provenance; do not erase excluded or
   pending candidates.
4. Update README corpus counts and composition when canonical totals change.
5. Run:

```bash
python3 automation/evolve.py validate --include-drafts
python3 -m unittest discover -s automation/tests -v
git diff --check
```

Review the final diff to ensure only intended cases, provenance, and count
updates are present. Promotion should be a human-reviewed change, never an
automatic side effect of collection.
