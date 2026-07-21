---
name: operating-benchmark-evolution
description: Operates LLVM-Issue-Bench release detection, candidate collection, validation, and CI. Use when evolving to a new LLVM stable tag, changing collection policy, running smoke checks, or diagnosing automation failures.
---

# Operating benchmark evolution

Keep release-window automation complete, auditable, and unable to promote an
unverified case by itself.

## Invariants

- Process only consecutive exact `llvmorg-X.1.0` stable tags. Ignore release
  candidates and patch releases.
- Use tag commit timestamps as the window boundaries: PR merge time must be
  after the old tag and at or before the new tag.
- Search only fixes merged into upstream `main`; release-branch backports are
  not independent benchmark cases.
- Preserve every automatic decision in the generated manifest and report.
- Keep generated cases under `automation/windows/` with `verified: false`.
- Never move a draft into a canonical family directory from automation CI.
- Never auto-merge generated branches or pull requests.
- Never store GitHub tokens or other credentials in repository files.

## Key files

- `automation/state.json`: last release window acknowledged by a merged staging
  PR.
- `automation/config.json`: upstream repository, family labels and paths, and
  bounded-fix limits.
- `automation/evolve.py`: tag detection, complete search pagination, screening,
  draft construction, validation, and historical smoke reconstruction.
- `.github/workflows/evolve.yml`: weekly release check and generated draft PR.
- `.github/workflows/validate.yml`: offline validation and live historical smoke
  test.
- `automation/README.md`: operator contract and repository prerequisites.

Read those files before changing behavior. Treat configuration, implementation,
tests, workflow, and documentation as one contract.

## Routine commands

Run from the repository root:

```bash
# Offline correctness checks.
python3 -m unittest discover -s automation/tests -v
python3 automation/evolve.py validate --include-drafts

# Read-only check for the next stable tag.
python3 automation/evolve.py detect

# Read-only end-to-end check against a known upstream case.
GITHUB_TOKEN=... python3 automation/evolve.py smoke \
  --from-tag llvmorg-20.1.0 --to-tag llvmorg-21.1.0 \
  --family csa --pull-request 151908 --issue 151854

# Collect a real newly released window.
GITHUB_TOKEN=... python3 automation/evolve.py collect \
  --from-tag llvmorg-X.1.0 --to-tag llvmorg-Y.1.0
```

Do not run `collect` merely to test a hypothetical future tag. Use unit tests
and `smoke`, which do not write release state.

## Changing collection policy

When labels, source paths, test paths, limits, or screening rules change:

1. Establish the upstream reason for the change. Do not broaden labels or paths
   only to make one test pass.
2. Update `automation/config.json` or `automation/evolve.py` at the source of
   truth.
3. Add focused tests for the changed inclusion, exclusion, pagination, or case
   construction behavior.
4. Run the offline tests, all-record validation, and live smoke command.
5. Update `automation/README.md` when the operational contract changes.
6. Review workflow permissions. Collection needs only `contents: write` and
   `pull-requests: write`; validation should remain read-only.

Configured labels are validated against live upstream labels before a real
collection. Never remove that failure mode: silent label drift silently loses
benchmark candidates.

## Diagnosing CI

Classify failures before changing code:

- **No release found:** expected between stable releases; do not alter state.
- **Configured label missing:** determine whether LLVM renamed or removed it,
  then update policy and tests.
- **GitHub search/rate failure:** retain throttling and recursive date splitting;
  verify token permissions and retry after reset.
- **Draft validation failure:** inspect generated JSON and fix construction;
  never weaken canonical `verified: true` or draft `verified: false` checks.
- **Draft PR creation failure:** verify repository Actions write permissions and
  branch state. Do not force-push a human-owned branch.
- **Smoke failure:** check whether the historical fixture or upstream metadata
  changed before replacing the fixture.

## Completion checks

Before reporting an automation change complete:

- Unit tests pass.
- All canonical records and staged drafts validate.
- Live smoke reconstruction passes when network access is available.
- `git diff --check` passes.
- Release state was not advanced by a test.
- No generated draft has `verified: true`.
- No credential, agent attribution, or conversation metadata was added.
