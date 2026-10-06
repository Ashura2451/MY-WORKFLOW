---
name: aios-audit
description: Evaluate whether the result satisfies the task contract, repository truth, architecture, scope, and validation expectations. Use after implementation or when a result must be reviewed.
---

# AIOS Audit

Use this skill to decide whether the work passes, needs remediation, or must escalate.

## Audit questions

- Did the work satisfy the stated objective and acceptance criteria?
- Does the Result Contract task ID exactly match the Task Contract?
- Did it respect the approved scope and architecture?
- Are reported changed paths inside explicitly included paths and outside
  excluded paths? If scope is semantic, is there an assessment with evidence?
- Does the transported validation evidence show that real behavior was
  validated appropriately?
- Does each required validation have a positive result and explicit source?
  Distinguish executor-reported, control-plane-observed, independently
  rerun/reviewed, and simulated evidence.
- Did it leave the repo truth and state in a coherent condition?
- Is there technical debt, drift, or hidden risk that needs follow-up?

## Outputs

- PASS
- REMEDIATE
- ESCALATE

## Guardrails

- Audit must be independent enough to catch regressions.
- The executor’s output remains evidence, not authority.
- Provenance labels classify claims; they do not authenticate an executor,
  command, or result.
- Apply the supplied ORCHESTRA authority and handoff contracts when
  instructions or evidence conflict.
- Architectural drift or intrusive scope changes should block or escalate.
