# LLVM-Issue-Bench

**LLVM-Issue-Bench** is a continuously evolving benchmark of **639 reproducible
real-world LLVM issues** spanning the frontend, middle-end, and binary-level
subprojects of the LLVM compiler infrastructure. It is designed for evaluating LLM-driven coding agents on bug localization and
repair tasks in production compiler code.

This repository hosts the **benchmark data only**. The companion evaluation
harness, **Bencher**, is released separately.

## Corpus Composition

| Family       | Bug type       | Easy | Medium | Hard | Total   |
| ------------ | -------------- | ---: | -----: | ---: | ------: |
| clang-tidy   | diagnostic     |   26 |     54 |   19 |      99 |
| CSA          | crash          |   12 |     14 |    7 |      33 |
|              | diagnostic     |    7 |     24 |    8 |      39 |
|              | *subtotal*     | *19* |   *38* | *15* |    *72* |
| Middle-end   | crash          |  254 |     49 |   26 |     329 |
|              | miscompilation |   96 |     19 |   14 |     129 |
|              | *subtotal*     | *350*|   *68* | *40* |   *458* |
| BOLT         | crash          |    1 |      2 |    4 |       7 |
|              | correctness    |    1 |      0 |    2 |       3 |
|              | *subtotal*     |  *2* |    *2* |  *6* |    *10* |
| **Total**    |                |**397**| **162**| **80**| **639** |

## Repository Layout

```
LLVM-Issue-Bench/
├── frontend/
│   ├── clang-tidy/        # 99  clang-tidy diagnostic cases
│   └── csa/               # 72  Clang Static Analyzer cases
├── middle/                # 458 LLVM middle-end (IR optimization) cases
└── bolt/                  # 10  LLVM-BOLT binary-rewriting cases
```

Every case is a single self-contained JSON file. The filename is the upstream
LLVM issue number (e.g., `100298.json`); when multiple retained cases map to
the same upstream issue ID, the collision-fallback form `<bug_id>-<suffix>.json`
is used.

## Difficulty Taxonomy

Difficulty approximates structural fix scope using the accepted upstream
patch. It is derived uniformly from the `properties.is_single_func_fix` and
`properties.is_single_file_fix` fields:

| Level   | Definition                                       |
| ------- | ------------------------------------------------ |
| Easy    | Fix confined to **one function in one file**     |
| Medium  | Fix touches **multiple functions in one file**   |
| Hard    | Fix spans **multiple files**                     |

This is not a perfect measure of semantic difficulty, but it provides a
simple, auditable way to stratify tasks by the amount of code structure the
human fix had to cross.

## Case Schema

Each case is a self-contained JSON record. The schema cleanly separates an
**agent-visible (public)** portion from an **oracle (private)** portion that
Bencher withholds from the agent at evaluation time.

### Agent-visible fields

| Field              | Description                                                                                  |
| ------------------ | -------------------------------------------------------------------------------------------- |
| `base_commit`      | The buggy LLVM commit to check out                                                           |
| `bug_id`           | Upstream LLVM issue number                                                                   |
| `bug_type`         | High-level failure family: `crash`, `miscompilation`, `diagnostic`, `correctness`, ...       |
| `issue`            | Preserved upstream issue: `title`, `author`, `body`, `comments`, `labels`                    |
| `issue_url`        | URL of the upstream GitHub issue                                                             |
| `lit_test_dir`     | Directories under which reconstructed lit tests should be installed                          |
| `tests`            | Reconstructed regression test payloads (file, lit `commands`, and per-test bodies)           |
| `knowledge_cutoff` | ISO 8601 UTC timestamp of public visibility (typically PR merge time)                        |
| `properties`       | Fix-shape metadata: `is_single_file_fix`, `is_single_func_fix`, `difficulty`                 |

### Oracle (private) fields

| Field      | Description                                                                                  |
| ---------- | -------------------------------------------------------------------------------------------- |
| `patch`    | The upstream fix commit (commit metadata, message, and unified diff). Used for grading only. |
| `hints`    | Structured localization ground truth: affected files, line ranges, components, fix commit    |
| `verified` | Whether the case has been verified to reproduce at the pinned base commit                    |

### Optional classification fields

| Field          | Description                                                                              |
| -------------- | ---------------------------------------------------------------------------------------- |
| `problem_type` | Finer-grained CSA categorization (`false_positive`, `false_negative`, `modeling_gap`, …) |
| `type`         | Structured patch classification (`primary`, `intent`, `subsystems`, `arch`, `checkers`)  |
| `tag_window`   | Release interval the case was discovered in (`from_tag`/`to_tag`, `from_label`/`to_label`) |

#### Test entry format

```jsonc
"tests": [
  {
    "file":     "llvm/test/Transforms/InstCombine/pr100298.ll",
    "commands": ["opt -S -passes=instcombine < %s"],
    "tests": [
      { "test_name": "pr100298", "test_body": "; ... IR reproducer ..." }
    ]
  }
]
```

For example, clang-tidy cases drive tests via `%check_clang_tidy`, while
middle-end cases use `opt` commands over LLVM-IR reproducers.

## Public / Private Split for Evaluation

LLVM-Issue-Bench encodes ground truth in the *same* JSON record for archival
convenience. When running an evaluation harness (such as Bencher), implementers
**must** withhold `patch`, `hints`, and the upstream fix commit hash from the
agent. Bencher additionally rewrites every prefix of the fix-commit hash
(down to seven characters) in issue text and comments as `[REDACTED]`, to
prevent direct recovery from issue metadata.

The expected evaluation split is:

- **Bug-localization task** — Agent sees: `base_commit`, `lit_test_dir`,
  reconstructed failing `tests`, redacted `issue`. Grading uses `hints`.
- **Bug-repair task** — Agent additionally sees `issue` (with hash redactions)
  and may receive localization hints. Grading reruns the unmodified
  reconstructed regression tests and (in the paper) is followed by expert
  review against `patch`.

## Per-Family Notes

### Middle-end (`middle/`)

LLVM IR optimizer and analysis bugs, dominated by `crash` and
`miscompilation` failures in components such as `LoopVectorize`,
`InstCombine`, `SCEV`, and `ValueTracking`. Reproducers are LLVM-IR `.ll`
files driven through `opt`. Reused and re-examined the success cases from
[`llvm-autofix`](https://github.com/dtcxzyw/llvm-autofix).

### clang-tidy (`frontend/clang-tidy/`)

Diagnostic-quality bugs in clang-tidy checks (false positives, false
negatives, wrong diagnostic source locations, fix-it issues). Tests use
`%check_clang_tidy` under `clang-tools-extra/test/clang-tidy/`.

### Clang Static Analyzer (`frontend/csa/`)

Crash and diagnostic bugs in the Clang Static Analyzer. Cases populate the
optional `problem_type` (e.g., `false_positive`, `modeling_gap`) and a
structured `type` object oriented around analyzer subsystems. Tests live
under `clang/test/Analysis/`.

### LLVM-BOLT (`bolt/`)

Binary-rewriting correctness, crash, performance, and compatibility bugs in
LLVM-BOLT. Tests live under `bolt/test/`. The smaller corpus reflects the
narrower upstream issue volume for this subproject.

## Automated Evolution

The benchmark watches upstream LLVM's exact `llvmorg-X.1.0` stable tags and
stages the next consecutive release window automatically. A weekly Wednesday
GitHub Actions check remains idle between releases. When a new stable tag
appears, it collects label-scoped fixing pull requests, screens linked issues
for the corpus criteria, reconstructs draft records from accepted tests and
patches, and opens a dedicated **draft pull request** with an auditable
selection report.

Automation never inserts an unexecuted case into the canonical corpus. Drafts
remain under `automation/windows/` with `verified: false` until their tests are
confirmed to fail at the pinned base commit, pass at the fix commit, and receive
curation review. See [`automation/README.md`](automation/README.md) for the
pipeline design, configuration, commands, CI permissions, and promotion
checklist.

## Intended Use

LLVM-Issue-Bench is intended for:

- evaluating LLM-driven coding agents on real LLVM debugging and repair,
- comparing agent **harnesses**, **MCPs**, and **Skills** under the same
  task distribution,
- contamination-aware time-sliced studies via `knowledge_cutoff` and
  `tag_window`,
- regression-style tracking of agent capability over time as new LLVM
  releases ship.

It is **not** a sealed hidden-test benchmark. Reported numbers should
distinguish *test-passing* repair rate from *expert-verified* repair rate, and
should account for the contamination caveats discussed above and in the paper.

Please also cite [`llvm-autofix`](https://github.com/dtcxzyw/llvm-autofix) when
using the middle-end subset, as those cases are reused and re-examined from
that project.

## License

The benchmark metadata, schema, and curation scripts are released under the
Apache License 2.0 with LLVM Exceptions, matching the upstream LLVM project.
Issue text, comments, and patches preserved in each record retain the license
and authorship of their upstream LLVM contributors.

## Contributing

Bug reports, additional cases, and corrections are welcome via GitHub issues
and pull requests. New cases should follow the schema above, include a
verified reproduction at the pinned `base_commit`, and pass the same
collection criteria (linked fixing PR, concrete reproducer, task-relevant
label, bounded single-session repair).
