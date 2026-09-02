---
name: develop
description: Implement the accepted task contract while respecting scope, architecture, and validation requirements. Use after a decision is decided and the work is within the approved boundaries.
---

# Develop

Use this skill to implement the accepted task under AIOS governance.

## Preconditions

Before writing code, confirm:

- the task contract is present and current
- the objective is within scope
- the required decision state is not `Unknown` or `Conflicted`
- the repo truth is acceptable for the task
- validation requirements are understood

## Procedure

1. Read the relevant repo files and current context.
2. Inspect the exact implementation site.
3. Confirm the architecture and scope still match the task.
4. Implement the smallest change that satisfies the contract.
5. Validate the changed behavior with the repo’s real toolchain when available.
6. Report the result and any unknowns, risks, or remaining decisions.

## Guardrails

- Do not expand scope without a new objective or explicit approval.
- Do not make architecture authority from the development step.
- If architecture is insufficient, stop and route back to `architect`.
- Keep changes material but minimal.

## Output

- files changed
- validation evidence
- scope and architecture impact
- follow-up or risk notes
