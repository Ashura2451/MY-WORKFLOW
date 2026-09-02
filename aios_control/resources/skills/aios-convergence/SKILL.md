---
name: aios-convergence
description: Reduce drift between current repository reality and the authoritative truth artifacts. Use when truth is stale, drift is detected, or the next objective requires convergence.
---

# AIOS Convergence

Use this skill when the repo or state is drifting away from the canonical truth model.

## Trigger

- truth status is stale or unknown
- architecture drift is detected
- state no longer matches the current objective
- a task has become materially out of sync with the repo

## Procedure

1. Identify which truth or state artifact is out of alignment.
2. Determine whether this is a real repo change, a sync-only change, or a stale context artifact.
3. Refresh or repair the correct artifacts without rewriting unrelated material.
4. Re-run the relevant validation if the convergence changes behavior or structure.

## Guardrails

- Convergence is not architecture creation.
- It repairs truth and state coherence, not the product direction.
- If the required fix is a business or technical decision, route to governance or architect.
