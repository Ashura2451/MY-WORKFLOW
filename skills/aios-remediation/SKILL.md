---
name: aios-remediation
description: Execute the bounded remediation loop for failed validation, defects, or unresolved risk. Use when a task needs a controlled corrective pass rather than blind retries.
---

# AIOS Remediation

This Executor-facing skill runs the controlled remediation loop. The Planner
may review transported failure evidence and authorize bounded remediation, but
does not run commands or make repository changes.

## Procedure

1. The Executor captures the failure and evidence.
2. Identify the root cause and scope of the issue from repository inspection.
3. The Executor fixes only the root cause and relevant side effects.
4. The Executor re-runs relevant validation or regression checks and reports
   the outcome in the ResultPacket.
5. If the issue repeats, stop before the retry budget is exhausted and escalate.

## Guardrails

- Remediation is bounded by the task contract and the retry budget.
- Do not re-try endlessly without learning.
- If the failure indicates a missing architecture decision, route to `architect`.
