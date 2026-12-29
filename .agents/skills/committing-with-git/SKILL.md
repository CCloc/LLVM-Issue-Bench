---
name: committing-with-git
description: Formalizes LLVM-Issue-Bench commit messages and authorship. Use whenever the user asks to create a git commit, draft a commit message, or review a proposed commit message.
---

# Git commit

## Message format

Every commit message must use:

```text
<type>: <title>

<body>
```

- Use exactly one allowed lowercase type, followed by a colon and one space.
- Write a concise, imperative title with no trailing period.
- Add a blank line, then a meaningful body describing what changed, why it changed, and relevant tests or risks.
- Keep the title focused on the commit's purpose. Do not merely list files.
- Do not omit the body.

## Types

| Type | Use for |
| --- | --- |
| `feat` | A new user-facing capability |
| `fix` | A bug or correctness fix |
| `docs` | Documentation-only changes |
| `refactor` | Internal restructuring without intended behavior change |
| `test` | Test additions or corrections |
| `chore` | Repository maintenance not covered by another type |
| `perf` | Performance improvements |
| `ci` | CI or automation changes |
| `style` | Formatting-only changes |
| `build` | Build system, packaging, or dependency changes |

Choose the type that represents the primary reason for the commit.

## Authorship

- The sole author must be the human maintainer making the change, using the repository's configured `user.name` and `user.email`.
- Rely on the repository's existing `user.name` and `user.email`; never modify Git configuration.
- Before committing, verify that the effective local identity belongs to that maintainer, not to an agent, tool, or automation. If it does not, stop and report the mismatch.
- Never set an agent, model, tool, or automation identity with `--author`.
- Never add agent attribution such as `Co-Authored-By`, `Signed-off-by`, `Generated-by`, or similar trailers.
- Do not add any co-author trailer. Only the maintainer's own account may be credited.

## Commit workflow

Only create a commit when the user explicitly asks.

1. In parallel, inspect:
   - `git status --short` for all tracked and untracked changes.
   - `git diff` and `git diff --cached` for unstaged and staged changes.
   - Recent `git log` subjects for repository context.
   - Effective `git config user.name` and `git config user.email` for authorship verification.
2. Exclude unrelated changes and files likely to contain secrets. Warn if the requested commit includes a likely secret.
3. Stage only the relevant files.
4. Commit using a HEREDOC so the title and body retain their formatting:

```sh
git commit -m "$(cat <<'EOF'
<type>: <title>

<body>
EOF
)"
```

5. Run `git status --short` after the commit and verify the resulting commit author and message.

Never use interactive Git flags, skip hooks, amend, rewrite history, or push unless the user's explicit request and repository rules permit it. If a hook rejects the commit, fix the issue and create a new commit; do not amend the failed commit.

## Examples

```text
ci: add self-evolving LLVM release pipeline

Detect consecutive LLVM stable tags, screen linked upstream fixes, and stage
unverified benchmark drafts behind a human review gate.
```

```text
docs: document benchmark case promotion

Describe fail-before/pass-after reproduction, oracle-data isolation, metadata
review, and the checks required before moving a draft into the corpus.
```
