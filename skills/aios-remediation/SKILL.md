---
name: aios-remediation
description: Execute the bounded remediation loop for failed validation, defects, or unresolved risk. Use when a task needs a controlled corrective pass rather than blind retries.
---

# AIOS Remediation

This skill runs the controlled remediation loop.

## Procedure

1. Capture the failure and the evidence.
2. Identify the root cause and scope of the issue.
3. Fix only the root cause and relevant side effects.
4. Re-run the relevant validation or regression check.
5. If the issue repeats, stop before the retry budget is exhausted and escalate.

## Guardrails

- Remediation is bounded by the task contract and the retry budget.
- Do not re-try endlessly without learning.
- If the failure indicates a missing architecture decision, route to `architect`.
