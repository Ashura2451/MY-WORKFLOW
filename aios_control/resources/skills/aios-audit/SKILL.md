---
name: aios-audit
description: Evaluate whether the result satisfies the task contract, repository truth, architecture, scope, and validation expectations. Use after implementation or when a result must be reviewed.
---

# AIOS Audit

Use this skill to decide whether the work passes, needs remediation, or must escalate.

## Audit questions

- Did the work satisfy the stated objective and acceptance criteria?
- Did it respect the approved scope and architecture?
- Did it validate real behavior appropriately?
- Did it leave the repo truth and state in a coherent condition?
- Is there technical debt, drift, or hidden risk that needs follow-up?

## Outputs

- PASS
- REMEDIATE
- ESCALATE

## Guardrails

- Audit must be independent enough to catch regressions.
- The executor’s output remains evidence, not authority.
- Architectural drift or intrusive scope changes should block or escalate.
