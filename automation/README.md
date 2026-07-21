# Self-evolving release-window pipeline

The automation in this directory turns a new upstream LLVM `X.1.0` stable tag
into a reviewable set of benchmark drafts. It automates evidence collection but
does not claim that an unexecuted test is reproducible.

## Lifecycle

```diagram
┌───────────────────┐    ┌────────────────────┐    ┌────────────────────┐
│ Weekly stable-tag │───▶│ Label-scoped PR    │───▶│ Linked issue and   │
│ check             │    │ discovery          │    │ reproducer screen  │
└───────────────────┘    └────────────────────┘    └─────────┬──────────┘
                                                            │
                                                            ▼
┌───────────────────┐    ┌────────────────────┐    ┌────────────────────┐
│ Curator promotes  │◀───│ Reproduce before  │◀───│ Generate draft JSON│
│ verified cases    │    │ and after the fix  │    │ and a draft PR     │
└───────────────────┘    └────────────────────┘    └────────────────────┘
```

1. `evolve.py detect` queries upstream tags and compares them with
   `state.json`. Release candidates and patch releases are ignored; only an
   exact `llvmorg-X.1.0` advances the window. LLVM schedules final releases on
   Tuesdays, so CI checks each Wednesday and normally detects one within a day.
2. For each configured family, collection searches merged pull requests over
   the tag timestamp window, restricted to changes merged into `main` so
   release-branch backports cannot create duplicate or wrongly based cases. If
   a GitHub search would exceed its 1,000-result cap, the date range is split
   recursively so results are not silently lost. Configured labels are checked
   against the live upstream label set before collection begins, and search
   requests are throttled below GitHub's authenticated search limit.
3. A pull request is screened for a linked fixing issue, target-family source
   changes, a changed lit test, a concrete reproducer signal, and bounded fix
   size. Limits and labels live in `config.json` and are preserved by hash in
   the generated manifest.
4. The collector archives issue text/comments, the exact merge commit and
   patch, its first parent as `base_commit`, post-fix test payloads and `RUN:`
   commands, changed textual support files under the test tree, fix-scope
   metadata, and tag-window provenance.
5. GitHub Actions commits drafts under `automation/windows/<from>--<to>/` to a
   dedicated automation branch and opens a **draft pull request**. It never
   changes canonical benchmark directories or merges the PR.
6. A draft is promoted only after its test fails for the expected reason at
   `base_commit`, passes at `hints.fix_commit`, and receives curation review.
   Promotion consists of setting `verified` to `true`, moving it to the family
   destination, and running validation.

The explicit reproduction gate is important: GitHub metadata can prove that a
test and source fix were accepted together, but it cannot prove that the
reconstructed test is usable in the pinned build environment.

## Commands

The implementation has no third-party Python dependencies.

```bash
# Validate all 639 current cases and any staged drafts.
python3 automation/evolve.py validate --include-drafts

# Check whether the next stable release exists. This is currently expected to
# wait for llvmorg-23.1.0.
python3 automation/evolve.py detect

# Reproduce the collection step manually after the upstream tag exists.
GITHUB_TOKEN=... python3 automation/evolve.py collect \
  --from-tag llvmorg-22.1.0 \
  --to-tag llvmorg-23.1.0

# Run unit tests without contacting GitHub.
python3 -m unittest discover -s automation/tests -v

# Exercise the live API path against a known historical case without writing.
GITHUB_TOKEN=... python3 automation/evolve.py smoke \
  --from-tag llvmorg-20.1.0 --to-tag llvmorg-21.1.0 \
  --family csa --pull-request 151908 --issue 151854
```

`GITHUB_TOKEN` is strongly recommended for collection. An unauthenticated run
will generally exhaust GitHub's API and search limits before a half-year window
is complete. Never place a token in `config.json`.

## Generated output

Each window contains:

- `manifest.json`: immutable release provenance, configuration hash, summary,
  and a machine-readable decision for each investigated fixing PR/issue;
- `REPORT.md`: human-readable selection results and promotion checklist;
- `drafts/<family>/*.json`: schema-compatible cases with `verified: false`.

Merging a generated draft PR advances `state.json`. This acknowledges that the
window was collected; it does **not** promote every draft. Verified cases can be
promoted in one or more smaller follow-up PRs.

## Selection policy

The default source/test paths follow the four benchmark families in the paper.
The middle-end search labels are intentionally explicit so the policy remains
auditable. Update `config.json` when LLVM creates or renames a relevant label.

Automatic exclusions are recorded rather than hidden. Important defaults are:

- at most 30 changed files, 12 production files, and 1,500 changed lines;
- a linked LLVM issue (an explicit closing reference is required for automatic
  drafting; direct issue URLs are retained for manual linkage review);
- a source change under the family path and a non-removed lit test change;
- at least one reconstructable `RUN:` command;
- a reproducer signal in the issue or its comments.

These are high-recall structural screens, not a replacement for compiler-expert
review. In particular, enhancement labels are not rejected automatically
because the existing corpus contains bounded diagnostic bugs filed that way.

## Repository setup required before enabling scheduled writes

1. In **Settings → Actions → General → Workflow permissions**, grant
   `Read and write permissions` and allow GitHub Actions to create pull
   requests. The workflow requests only `contents: write` and
   `pull-requests: write`.
2. Keep branch protection on `main`; require the benchmark validation workflow
   and human approval. Do not enable auto-merge for automation branches.
3. Pull requests opened with the repository `GITHUB_TOKEN` do not trigger a new
   `pull_request` workflow. Before marking a generated draft ready, have a
   curator push a reviewed change or close and reopen the PR so required checks
   run against the generated branch commit.
4. For automated reproduction, provide Linux self-hosted runners (or equivalent
   cloud workers) with enough disk/CPU for LLVM builds and a shared compiler
   cache. Until those workers exist, use the generated checklist and retain the
   manual `verified` gate.
5. Review family label/path configuration once per release cycle. LLVM's label
   taxonomy evolves independently of this repository.

LLVM publishes its approximate six-month cadence and exact current schedule in
the official [release documentation](https://llvm.org/docs/HowToReleaseLLVM.html).
