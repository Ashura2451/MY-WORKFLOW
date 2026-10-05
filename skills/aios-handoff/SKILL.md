---
name: aios-handoff
description: Prepare a clean handoff for a Planner, Executor, reviewer, or owner. Use whenever a task pauses, completes, requests evidence, or escalates.
---

# AIOS Handoff

This skill prepares the transition to the next stage without hiding uncertainty.

It supports these provider-neutral transitions:

- Planner to Executor: an **Execution Packet**, rendered from the internal Task
  Contract and selected canonical capabilities.
- Executor to Planner: a **Result Packet**, rendered from the internal Result
  Contract and observed evidence.
- Planner to Executor for missing repository facts: an **Evidence Request**.
- Executor to Planner with inspected facts: a bounded **Evidence Packet**.
- Executor to the next executor or Business Owner: the relevant result, evidence,
  decisions required, and next step.

The packet is the sole human transfer boundary for ordinary work. It carries
context but is not canonical truth or a separate state system. The typed Task
Contract and Result Contract remain internal protocol objects used by the
control plane and its audit logic.

## Contents

- current progress
- objective status
- scope summary
- explicit included/excluded paths and task-bound approval evidence when
  required by the task
- needed decisions or unresolved risks
- validation evidence
- validation outcome and provenance, distinguishing reported claims from
  independent reruns/reviews and reference simulations
- recommended next step
- explicit recipient and handoff type

## Guardrails

- Do not make a handoff substitute for a decision.
- If an unresolved architecture question exists, surface it clearly.
- Keep the summary factual and concise.
- Never claim repository inspection or validation that was not actually provided
  in transported evidence or actually performed by the Executor. The Planner
  has no direct repository access and must not claim to have run repository
  commands.
- Do not imply that provenance labels authenticate an identity or result.
- Keep evidence requests bounded: state what is needed, why, where to inspect,
  and what response to return.
- Keep unresolved authority, architecture, and business decisions visible for
  the recipient who owns them.
