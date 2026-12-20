# Develop: local Git handling (read when an existing repository is available)

Git is an existing host capability, not an installation-managed service. An explicit integration: off policy prohibits local Git writes. An absent block or integration field means automatic capability detection, not off; integration: on remains a supported legacy marker. A malformed or contradictory policy is unresolved only for the affected operation. If there is no repository, report that fact and do not initialize one merely because Git is installed.

Read optional owner preferences when present. Preferences describe how to work; they do not grant authority. Follow established repository conventions before generic defaults.

## Inspect before acting

Use git status --short, the current branch, relevant history, configured upstream, and local diffs. Preserve unrelated work. Never stage the entire working tree by default, and never change the user's identity configuration.

Reuse the current branch unless the assignment or established project policy requires a different one. Do not create or switch branches merely because Git is available. If a new branch is authorized, follow the repository's actual naming convention; use any configured prefix only when it fits that convention.

## Determine the comparison/base branch

Do not assume main or master. Resolve the relevant base from, in order:

1. An explicit base supplied by the task, pull request, or project policy.
2. The repository's declared default branch from hosting metadata or a locally available symbolic remote default reference (for example, refs/remotes/<remote>/HEAD).
3. The current branch's configured upstream when that is the intended comparison target.
4. A base established by repository history or an explicit human instruction.

Do not contact a remote solely to discover a base. Remote queries and fetches require authorization for remote synchronization. If no reliable base is available, state which comparison is possible and what remains unknown. Ask only when the uncertainty materially changes a review, merge, or synchronization decision.

## Local checkpoints

Follow the repository's commit style and any explicit owner preference. If no convention exists, use a clear, concise imperative subject; Conventional Commits are acceptable but not mandatory.

A cohesive end-of-outcome commit is the ordinary default when the assignment permits local checkpoints. Earlier checkpoints are useful for long-running or interruptible work when they preserve a meaningful, verified state. Do not manufacture a commit for every file, checkbox, or arbitrary milestone. Respect an explicit manual-commit preference.

Before committing, inspect the final diff and stage only the intended paths. Use the repository owner's existing author and committer identity. Never change user.name, user.email, author, or committer to identify an AI or tool. Do not add AI/tool co-author attribution unless the Business Owner explicitly authorizes that specific attribution.

Commit only work that actually landed and meets the checkpoint's verification bar. A failing check does not justify hiding or omitting the failure.

## Remote and destructive operations

Inspect local history and refs by default. Fetch or pull only when the assignment or applicable policy authorizes remote synchronization. Pushes, pull requests, publication, deployment, rebase, force-push, destructive reset, clean, and overwrite operations require explicit authority for the specific operation. Do not infer it from a previous commit or the mere existence of a remote.

## Report

State the branch and base used, the comparison range, what was committed (or why no commit was made), and whether remote freshness was actually checked. Distinguish local success from remote synchronization or publication.
