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

- A commit written by Claude is authored and committed as `Claude <noreply@anthropic.com>` and ends with the Claude Code trailer naming the model that wrote it, such as `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Pass the identity per command, with `--author` and the `GIT_COMMITTER_NAME` and `GIT_COMMITTER_EMAIL` environment variables; never modify Git configuration.
- A commit written by a human maintainer uses the repository's configured `user.name` and `user.email` and carries no agent trailer.
- Never add attribution for any other agent, tool, or platform, such as `Amp-Thread-ID`, `Generated-by`, or `Signed-off-by` lines, and never add a personal email address to commit metadata that the maintainer did not choose.
- Before pushing, read each new commit's author, committer, and full message, including trailers, and fix any mismatch first.

## Commit workflow

Only create a commit when the user explicitly asks.

1. In parallel, inspect:
   - `git status --short` for all tracked and untracked changes.
   - `git diff` and `git diff --cached` for unstaged and staged changes.
   - Recent `git log` subjects for repository context.
   - Who is writing the commit, which decides the identity under Authorship.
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
