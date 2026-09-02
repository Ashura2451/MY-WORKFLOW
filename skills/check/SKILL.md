---
name: check
description: Verify and review a change with the right depth for the current objective. Use for runtime verification, review, and final quality checks before merge or handoff.
---

# Check

This skill contains two modes: `verify` and `review`.

## `/check verify`

Use this mode to prove the changed behavior works in the real application environment where possible.

- run the real commands that exercise the changed behavior
- inspect runtime behavior, not just static output
- compare the result to the acceptance criteria
- record command names, output, and failures explicitly

## `/check review`

Use this mode for an independent fresh review of the result.

- check scope compliance
- check architecture compliance
- look for regressions or unnecessary complexity
- identify missing validation or hidden assumptions

## Procedure

1. Confirm what changed.
2. Select the right verification depth for the task.
3. Run the real validation that matches the task risk.
4. Record the evidence and any remaining recommendations.

## Guardrails

- Do not collapse verification into a unit-test-only check.
- Do not claim success without evidence.
- If runtime proof is unavailable, say so explicitly.

## Workflow depth mapping

- Prototype: self-check or lightweight verification
- Alpha: runtime verification
- Beta: verification plus regression tests
- GA: verification, review, and documentation

Use the least ceremony that still protects the objective.
