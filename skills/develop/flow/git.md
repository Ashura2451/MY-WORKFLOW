# Develop: local Git handling (read when an existing repository is available)

Read this when `git` is usable and the approved workspace is already a
repository. `integration: off` is an explicit prohibition on local Git writes.
An absent block or absent `integration` field means automatic capability
detection, not `off`; `integration: on` remains a supported legacy marker.
Use `unresolved` only when an applicable policy is genuinely malformed or
contradictory for the operation under consideration. If there is no repository,
report that fact and do not initialize one merely because Git is installed.

Read optional preferences: `branch prefix` (default `feat/`) and `commit`
(`per-milestone` default, `end-of-build`, or `manual`). These preferences do
not grant authority. Routine local checkpoints covered by the approved
assignment do not need a separate Git activation request; pushes and PRs are
outward actions and always require explicit authorization.

**Inspect the repository first.** Use `git status --short`, the current branch,
relevant history, and local diffs. Never stage the entire working tree by
default, and never change the user's identity configuration.

## Branch and remote freshness

- Reuse the current branch and honor established main-only or protected-branch
  conventions. Do not create or switch branches merely because Git is
  available.
- Create or switch to another branch only when the assignment or existing
  project policy explicitly requires it and the operation is authorized. If a
  branch is authorized, use the optional prefix and change type; otherwise the
  current branch is the working branch.
- Inspect local history and refs by default. Fetch or pull only when remote
  synchronization is authorized; do not treat a missing remote check as proof
  that local work is unsafe.

## Commit (as milestones land, per the `commit` setting)

- `per-milestone` (default) → when a meaningful milestone lands and applicable
  checks are green, commit just that milestone's intended files.
- `end-of-build` → one local checkpoint when the approved build lands.
- `manual` → never commit; the engineer does.

Before committing, inspect the final diff and stage only the intended milestone files; do not use `git add .` merely for convenience or include unrelated changes. Use the repository owner's existing author and committer identity. Never change `user.name`, `user.email`, author, or committer to identify an AI or tool. Do not add an AI/tool co-author trailer by default. Add any other identity or co-author attribution only when the Business Owner explicitly authorizes that specific attribution; this rule applies to every provider and tool.

Message: a **one line Conventional Commit subject**, no prose body. Type from the work (`feat`, `fix`, `refactor`, `test`, `chore`), optional scope from the feature, summary in the imperative:

```
feat(auth): add session persistence
```

The why lives in the spec and the PR, never in the commit body (single source). Commit only what actually landed and typechecks; never commit a half done milestone. Never push, publish, rebase, force-push, reset destructively, clean, or overwrite unrelated work unless the existing authorization explicitly covers that consequential operation.

## Report

Add one line to the `/develop` summary: the branch you are on, and what you committed (`fix(auth): … · 3 commits`), that commits are `manual`, that Git writes were explicitly prohibited, or that no repository/Git capability was available. If a policy conflict affected only a consequential operation, report that specific limitation rather than saying Git was not activated.
