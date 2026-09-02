---
name: audit
description: Refresh executor-facing project context and verify that repository guidance is useful, current, and subordinate to canonical truth. Use when onboarding, adapting to a repo, or repairing stale context.
---

# Audit

Use this skill to maintain useful project context without turning context into a competing architecture.

## Objective

Produce or repair repository context that helps the executor understand the project, its conventions, and its current state.

## Sources to consult

- `.aios/vision.md`
- `.aios/architecture.md`
- `.aios/repo_truth.md`
- `AGENTS.md` if present
- project README and current repo files

## Useful context surfaces

Keep only the context that materially improves execution:

- project overview
- coding standards
- library or framework usage patterns
- build plan or development flow
- UI rules, tokens, or registry when relevant
- progress/work state

Do not create nine generic context files for every project. Prefer a minimal, specific set that matches the actual repo.

## Procedure

1. Read the canonical truths and the current repo structure.
2. Identify stale or missing context.
3. Create or repair only the context files that help the next work session.
4. Distinguish state from truth.
5. Leave a clear note if a file is intentionally derived and subordinate.

## Guardrails

- `AGENTS.md` and similar files are context, not canonical truth.
- Do not duplicate `.aios/architecture.md` in another format.
- Flag stale context instead of silently preserving it.
- Keep context specific, current, and minimal.

## Output

A short, repo-appropriate context update that helps the next executor act safely and consistently.
