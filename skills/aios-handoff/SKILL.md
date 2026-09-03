---
name: aios-handoff
description: Prepare a clean handoff for a Planner, Executor, reviewer, or owner. Use whenever a task pauses, completes, requests evidence, or escalates.
---

# AIOS Handoff

This skill prepares the transition to the next stage without hiding uncertainty.

It supports these provider-neutral transitions:

- Planner to Executor: an **Execution Brief**, rendered from the Task Contract.
- Executor to Planner: a **Result**, rendered from the Result Contract.
- Planner to Executor for missing repository facts: an **Evidence Request**.
- Executor to Planner with inspected facts: an **Evidence Response**.
- Executor to the next executor or Business Owner: the relevant result, evidence,
  decisions required, and next step.

An **ORCHESTRA Session** may package the relevant contract and evidence for
transfer between actors. It is transport/context, not canonical truth or a
second state system. The Business Owner may copy labeled Session blocks between
actors; the underlying Task Contract and Result Contract remain authoritative.

## Contents

- current progress
- objective status
- scope summary
- needed decisions or unresolved risks
- validation evidence
- recommended next step
- explicit recipient and handoff type

## Guardrails

- Do not make a handoff substitute for a decision.
- If an unresolved architecture question exists, surface it clearly.
- Keep the summary factual and concise.
- Never claim repository inspection or validation that was not actually provided
  or performed.
- Keep evidence requests bounded: state what is needed, why, where to inspect,
  and what response to return.
- Keep unresolved authority, architecture, and business decisions visible for
  the recipient who owns them.
