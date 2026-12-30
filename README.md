# LLVM-Issue-Bench

[![Benchmark validation](https://github.com/CCloc/LLVM-Issue-Bench/actions/workflows/validate.yml/badge.svg)](https://github.com/CCloc/LLVM-Issue-Bench/actions/workflows/validate.yml)

LLVM-Issue-Bench is a continuously evolving benchmark of **936 reproducible,
real-world LLVM issues** for evaluating coding agents on compiler bug
localization and repair. The corpus spans clang-tidy, the Clang Static Analyzer
(CSA), LLVM middle-end optimization, and LLVM-BOLT.

Each case combines an upstream issue, a pinned buggy LLVM commit, reconstructed
lit tests, accepted-fix metadata, and localization ground truth. The repository
also contains the automation and curation guidance used to evolve the benchmark
at each LLVM stable release. The companion evaluation harness, **Bencher**, is
released separately.

## At a glance

- **936** reproducible issue-driven tasks across four compiler families
- Real accepted LLVM fixes with auditable upstream provenance
- Crash, miscompilation, diagnostic, and binary-rewriting correctness failures
- Easy, medium, and hard strata derived from accepted patch structure
- Contamination-aware task records with an explicit public/oracle boundary
- Automatic collection of consecutive LLVM `X.1.0` release windows

## Corpus composition

| Family | Bug type | Easy | Medium | Hard | Total |
| --- | --- | ---: | ---: | ---: | ---: |
| clang-tidy | diagnostic | 67 | 85 | 30 | 182 |
| CSA | crash | 15 | 15 | 9 | 39 |
|  | diagnostic | 10 | 29 | 8 | 47 |
|  | *subtotal* | *25* | *44* | *17* | *86* |
| Middle-end | crash | 354 | 66 | 34 | 454 |
|  | miscompilation | 148 | 28 | 24 | 200 |
|  | *subtotal* | *502* | *94* | *58* | *654* |
| BOLT | crash | 1 | 2 | 4 | 7 |
|  | correctness | 2 | 2 | 3 | 7 |
|  | *subtotal* | *3* | *4* | *7* | *14* |
| **Total** |  | **597** | **227** | **112** | **936** |

## Benchmark philosophy

LLVM-Issue-Bench is a **contamination-aware realism benchmark**, not a sealed
hidden test. Upstream issues, pull requests, reviews, and patches are public and
may appear in model training data. A successful agent must still turn that
information into useful compiler-engineering work inside a pinned checkout:

1. reproduce the lit failure;
2. localize the responsible compiler subsystem;
3. choose the appropriate repair layer;
4. modify production C++ code;
5. rebuild the affected targets;
6. pass the unmodified regression tests; and
7. produce a reviewer-plausible patch.

Results should distinguish test-passing repairs from expert-accepted repairs
and should report the task knowledge cutoff. Private case studies or newly
reported bugs remain better evidence for strictly unseen behavior; this corpus
provides breadth, reproducibility, and auditable comparison across real LLVM
development tasks.

## Repository layout

```text
LLVM-Issue-Bench/
├── frontend/
│   ├── clang-tidy/        # 182 clang-tidy diagnostic cases
│   └── csa/               # 86 Clang Static Analyzer cases
├── middle/                # 654 LLVM middle-end cases
├── bolt/                  # 14 LLVM-BOLT cases
├── automation/            # Release automation and staged release windows
├── .github/workflows/     # Validation and release-window CI
└── .agents/skills/        # Repository-specific agent operating guidance
```

Every benchmark case is one self-contained JSON file. The normal filename is
the upstream LLVM issue number, such as `100298.json`. When multiple retained
cases map to one issue, the collision form is
`<bug_id>-<fix-sha-prefix>.json`.

## Case format

The archival record contains both agent-visible task data and oracle data used
for grading.

### Agent-visible fields

| Field | Description |
| --- | --- |
| `base_commit` | Buggy LLVM commit to check out |
| `bug_id` | Upstream issue identifier |
| `bug_type` | User-visible failure class |
| `issue` | Preserved title, author, body, comments, and labels |
| `issue_url` | Canonical upstream issue URL |
| `lit_test_dir` | LLVM test directories used by the case |
| `tests` | Test paths, lit commands, bodies, and textual support files |
| `knowledge_cutoff` | UTC timestamp at which the accepted fix became public (issue creation time for middle-end cases inherited from llvm-bench) |
| `properties` | Fix-shape flags and derived difficulty |
| `tag_window` | Consecutive LLVM stable tags used for discovery, when available |

### Oracle fields

| Field | Description |
| --- | --- |
| `patch` | Accepted fix commit metadata and unified diff |
| `hints` | Fix commit and structured localization ground truth |
| `verified` | Whether fail-before/pass-after reproduction was confirmed |

Some families include additional classification fields such as CSA
`problem_type` or structured `type` metadata.

### Test entry example

```jsonc
"tests": [
  {
    "file": "llvm/test/Transforms/InstCombine/pr100298.ll",
    "commands": ["opt -S -passes=instcombine < %s"],
    "tests": [
      {
        "test_name": "pr100298",
        "test_body": "; ... LLVM IR reproducer ..."
      }
    ]
  }
]
```

clang-tidy cases typically use `%check_clang_tidy`; CSA cases use analyzer lit
helpers; middle-end cases drive tools such as `opt`; and BOLT cases use tests
under `bolt/test/`.

## Difficulty taxonomy

Difficulty approximates structural fix scope using the accepted production
patch:

| Level | Definition |
| --- | --- |
| **Easy** | One function in one production file |
| **Medium** | Multiple functions in one production file |
| **Hard** | Multiple production files |

The taxonomy is derived from `properties.is_single_func_fix` and
`properties.is_single_file_fix`. It is intentionally simple and auditable; it
does not claim to measure semantic difficulty perfectly.

## Evaluation boundary

The archival JSON format is convenient for distribution, but evaluation
harnesses **must not expose oracle data to the agent**.

- **Localization task:** expose the pinned checkout, reconstructed tests, and
  redacted issue context; grade against `hints`.
- **Repair task:** expose the issue and test environment, optionally with
  approved localization assistance; grade with the unmodified tests and expert
  review against the accepted behavior.

At minimum, withhold `patch`, `hints`, and the accepted fix hash. Redact every
recoverable prefix of that hash from issue text and comments. Bencher performs
this split and hash-prefix redaction before constructing tasks.

## Families

### clang-tidy

The `frontend/clang-tidy/` corpus covers false positives, false negatives,
incorrect source locations, and fix-it behavior. Tests live under
`clang-tools-extra/test/clang-tidy/`.

### Clang Static Analyzer

The `frontend/csa/` corpus covers crashes and diagnostic-quality bugs in the
analyzer engine, checkers, and models. Tests live under `clang/test/Analysis/`.

### LLVM middle-end

The `middle/` corpus covers optimizer and analysis crashes and
miscompilations, including InstCombine, loop optimizations, vectorizers, SCEV,
and ValueTracking. It builds on llvm-bench, the benchmark in
[`llvm-harness`](https://github.com/dtcxzyw/llvm-harness) (formerly
`llvm-autofix`), and keeps its record format. It differs from llvm-bench in
these ways:

- **Inherited cases.** 458 cases are llvm-bench's middle-end cases as of
  April 2026, unchanged. We dropped 16 cases from that snapshot because they
  failed to reproduce. Cases that llvm-bench added later are not imported.
- **New cases.** 196 cases come from the `llvmorg-22.1.0` → `llvmorg-23.1.0`
  window. This repository's automation collected them, and each was
  reproduced before promotion. 192 of them are not in llvm-bench.
- **Middle-end only.** llvm-bench also has backend crash and miscompilation
  cases; this corpus leaves them out.
- **Record details.** In the 196 new cases, `patch` is the whole fix commit,
  test changes included; `knowledge_cutoff` is the fix commit time; and
  `tag_window` names the release window, as in the other families. The 458
  inherited cases keep llvm-bench's conventions: `patch` holds only non-test
  changes, `knowledge_cutoff` is the issue creation time, and there is no
  `tag_window`.

### LLVM-BOLT

The `bolt/` corpus covers crashes and binary-rewriting correctness failures.
Its smaller size reflects BOLT's narrower upstream issue volume and more
specialized test infrastructure.

## Continuous evolution

The benchmark tracks consecutive LLVM `llvmorg-X.1.0` stable tags. A weekly
Wednesday workflow checks for a new release, discovers relevant fixes merged
into upstream `main`, screens them against the corpus criteria, reconstructs
draft records, and opens a reviewable staging pull request.

Automation never promotes an unexecuted case. Drafts remain under
`automation/windows/` with `verified: false` until a curator confirms that the
test fails for the intended reason at `base_commit`, passes at the accepted fix,
and satisfies the metadata and scope checks. See
[`automation/README.md`](automation/README.md) for the complete operating
contract.

### Release coverage

| Window | Status | Promoted cases |
| --- | --- | ---: |
| Up to `llvmorg-22.1.0` | complete | 639 |
| `llvmorg-22.1.0` → `llvmorg-23.1.0` | complete | 297 (196 middle-end, 83 clang-tidy, 14 CSA, 4 BOLT) |

`llvmorg-23.1.0` is the latest LLVM stable release. Its window produced 469
draft candidates. Every draft was executed; the 297 promoted cases failed at
`base_commit` and passed at the accepted fix. The rest stay under `drafts/`
because their tests do not isolate the reported bug or they are missed
optimizations, performance reports, or feature requests. The decision and
reason for every draft are in
[`CURATION.md`](automation/windows/llvmorg-22.1.0--llvmorg-23.1.0/CURATION.md),
and the full collection report is in
[`REPORT.md`](automation/windows/llvmorg-22.1.0--llvmorg-23.1.0/REPORT.md).
The next window opens at `llvmorg-24.1.0`.

## Validation

The validator has no third-party Python dependencies:

```bash
python3 -m unittest discover -s automation/tests -v
python3 automation/evolve.py validate --include-drafts
```

The first command tests release detection, complete search pagination, case
construction, and historical collection behavior. The second validates every
canonical case and any generated drafts.

## Intended use

LLVM-Issue-Bench supports:

- comparison of coding agents, harnesses, tools, and skills on the same tasks;
- compiler bug-localization and repair research;
- time-sliced studies using `knowledge_cutoff` and `tag_window`;
- regression tracking as agents and LLVM releases evolve; and
- analysis of test-passing versus expert-accepted repair quality.

When using the middle-end subset, also cite
[`llvm-harness`](https://github.com/dtcxzyw/llvm-harness); see
[Acknowledgements](#acknowledgements).

## Contributing

Issues and pull requests are welcome. A new canonical case must include:

- a linked accepted fixing PR;
- a concrete reproducer;
- a task-relevant family label;
- a bounded production repair;
- a reconstructed lit test;
- confirmed failure at the pinned base commit; and
- confirmed success after the accepted fix.

Generated candidates must remain unverified drafts until that evidence is
reviewed. Repository-specific operating and curation workflows are documented
under [`.agents/skills/`](.agents/skills/).

## Acknowledgements

- [llvm-harness](https://github.com/dtcxzyw/llvm-harness) (formerly
  `llvm-autofix`; Apache-2.0), the source of the middle-end cases. Cite it
  when you use that subset:

  ```bibtex
  @misc{zheng2026agentic,
    title         = {Agentic Harness for Real-World Compilers},
    author        = {Yingwei Zheng and Cong Li and Shaohua Li and Yuqun Zhang and Zhendong Su},
    year          = {2026},
    eprint        = {2603.20075},
    archivePrefix = {arXiv},
    primaryClass  = {cs.SE}
  }
  ```

- [LLVM](https://github.com/llvm/llvm-project) (Apache-2.0 with LLVM
  Exceptions), the source of every issue, fix, and test.

Tools used to reproduce cases:

- [CMake](https://cmake.org) (BSD-3-Clause)
- [Ninja](https://github.com/ninja-build/ninja) (Apache-2.0)
- [ccache](https://github.com/ccache/ccache) (GPL-3.0-or-later)
- [Z3](https://github.com/Z3Prover/z3) (MIT)

## License

Benchmark metadata, schema, and curation automation are released under the
Apache License 2.0 with LLVM Exceptions, matching the upstream LLVM project;
see [`LICENSE`](LICENSE). Preserved issue text, comments, and patches retain
their original upstream license and authorship.
