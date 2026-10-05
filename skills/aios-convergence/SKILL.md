---
name: aios-convergence
description: Reduce drift between current repository reality and the authoritative truth artifacts. Use when truth is stale, drift is detected, or the next objective requires convergence.
---

# AIOS Convergence

This Executor-facing capability reconciles repository state with the canonical
truth model. The Planner may identify apparent drift from supplied truth or
transported evidence and issue an Evidence Request or Truth Sync Instruction;
the Planner itself does not inspect, refresh, or repair repository files.

## Trigger

- truth status is stale or unknown
- architecture drift is detected
- state no longer matches the current objective
- a task has become materially out of sync with the repo

## Procedure

1. The Executor inspects the bounded repository area and identifies which truth
   or state artifact is out of alignment.
2. Determine from inspected evidence whether this is a real repo change, a
   sync-only change, or a stale context artifact.
3. The Executor refreshes or repairs the correct artifacts without rewriting
   unrelated material.
4. The Executor re-runs relevant validation if convergence changes behavior or
   structure, then returns the evidence to the Planner in the existing
   ResultPacket.

## Guardrails

- Convergence is not architecture creation.
- It repairs truth and state coherence, not the product direction.
- If the required fix is a business or technical decision, route to governance or architect.
