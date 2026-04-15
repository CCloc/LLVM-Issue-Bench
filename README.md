# llvmbench

`llvmbench` is a JSON-based benchmark for LLVM-related bug-fix and
regression cases.

This repository stores the benchmark data itself:

- dataset layout
- case format
- curated JSON cases

## Repository Layout

Top-level directories:

- `middle/`
  - Middle-end benchmark cases, from `llvm-autofix`
- `frontend/`
  - Frontend-oriented benchmark cases.
  - Current corpora:
    - `frontend/clang-tidy`
    - `frontend/csa`
- `bolt/`
  - LLVM BOLT benchmark cases.
  - Current corpus: `bolt`

## Dataset Inventory

Current JSON counts:

- `middle/llvm-autofix/`: 474 cases
- `frontend/clang-tidy/tag/`: 99 cases
- `frontend/csa/tag/`: 72 cases
- `bolt/tag/`: 10 cases

Total JSON files in the repository: 655

## File Naming

Each benchmark case is stored as one JSON file.

Naming convention:

- Default: `<bug_id>.json`
- Collision fallback: `<bug_id>-<suffix>.json`

The fallback form is used when multiple retained cases map to the same upstream
issue ID.

## Case Format

The canonical schema is documented in `SPEC.md`. In practice, each case uses a
stable JSON object with these core fields:

- `base_commit`
- `bug_id`
- `bug_type`
- `hints`
- `issue`
- `issue_url`
- `knowledge_cutoff`
- `lit_test_dir`
- `patch`
- `properties`
- `tests`
- `verified`

Common optional fields:

- `problem_type`
- `type`
- `tag_window`
- `test_commit`
- `test_commit_checkout_changed_files_only`

## Core Semantics

### `base_commit`

The buggy baseline commit.

### `bug_id`

The case identifier, usually derived from the upstream LLVM issue number.

### `bug_type`

High-level bug family. Current values used in the repository include:

- `crash`
- `miscompilation`
- `diagnostic`
- `performance`
- `correctness`
- `compatibility`

### `hints`

Structured localization hints for the fix, including:

- affected source files
- approximate line ranges
- component names
- upstream fix commit

### `issue`

Preserved upstream issue metadata:

- author
- body
- comments
- labels
- title

### `knowledge_cutoff`

An ISO 8601 UTC timestamp associated with the case. For tag-derived frontend and
tool datasets this is typically the PR merge time.

### `patch`

The textual upstream fix commit payload, including commit metadata, message, and
unified diff.

### `properties`

Lightweight fix-shape metadata:

- `is_single_file_fix`
- `is_single_func_fix`
- `difficulty`

### `tests`

Structured regression test payloads. A case may contain one or more test groups,
and each group records:

- `commands`
- `file`
- `tests`

Each test fragment records:

- `test_body`
- `test_name`

## Additional Classification Fields

Some datasets use richer optional classification fields.

### `problem_type`

Used when a dataset needs finer-grained issue categorization than `bug_type`.

Examples:

- `false_positive`
- `false_negative`
- `modeling_gap`
- `diagnostic_quality`
- `crash`
- `performance`

### `type`

Structured patch classification object.

Typical keys:

- `primary`
- `intent`
- `subsystems`
- `arch`
- `checkers`

Different datasets may populate different subsets depending on what is
meaningful for that benchmark family.

### `tag_window`

Used by tag-derived datasets to record the release interval from which a case
was discovered.

Typical keys:

- `from_label`
- `to_label`
- `from_tag`
- `to_tag`

## Dataset Families

### Middle-End

`middle/llvm-autofix/` stores LLVM middle-end bug-fix cases centered on upstream
issues, fixes, and lit-style regression tests.

These cases are mostly fix-oriented and heavily use:

- `bug_type`
- `hints`
- `patch`
- `tests`

### Clang-Tidy

`frontend/clang-tidy/` stores tag-window-derived frontend cases for
`clang-tidy`.

These cases commonly use:

- `bug_type = "diagnostic"`
- `tag_window`
- issue-driven metadata
- test files under `clang-tools-extra/test/clang-tidy/`

### CSA

`frontend/csa/` stores tag-window-derived Clang Static Analyzer cases.

These cases commonly use:

- `problem_type`
- structured `type` with analyzer-oriented classification
- test files under `clang/test/Analysis/`

### BOLT

`bolt/` stores tag-window-derived LLVM BOLT cases.

These cases commonly use:

- broader `bug_type` values such as `crash`, `performance`, `correctness`, and
  `compatibility`
- structured `type`
- test files under `bolt/test/`
