---
name: sync
description: Reconcile the repository’s current state with the active scope, context, decision status, and truth artifacts after work is complete. Use at the end of a meaningful task cycle.
---

# Sync

Use this skill to reconcile state after implementation and review.

## What to reconcile

- scope status
- project context or `AGENTS.md` staleness
- decision status and unresolved decision notes
- relevant truth or repo state markers
- workflow state and handoff notes

## Procedure

1. Confirm the task is materially complete or blocked.
2. Refresh only the files that were materially affected.
3. Avoid broad rewrites or churn.
4. Keep the canonical truth hierarchy intact.
5. Record handoff or next steps when required.

## Guardrails

- Do not rewrite every file after every task.
- Do not turn context into canonical truth.
- Do not treat sync as a second architecture engine.
- Use materiality: only changed files gain attention.

## Success condition

The active repo state matches the real implemented work without duplicating or overriding canonical truth.
