---
name: ai-systems
description: Engineer AI-enabled product behavior safely and measurably. Use when changing model calls, prompts, retrieval, tool use, automated decisions, model evaluations, or probabilistic-output safeguards.
---

# AI-system engineering

Use this capability for an AI-powered product feature, not for ORCHESTRA's own
Planner/Executor workflow. A model output is untrusted, probabilistic input to
the product; it does not gain authority over product policy, tools, secrets,
or canonical project truth.

## Procedure

1. Define the user outcome, automation boundary, accountable human/role,
   allowed inputs and outputs, data classes, model/provider assumptions, and
   failure-safe behavior. Separate advisory output from actions that can change
   money, access, durable data, or external systems.
2. Map every trust boundary: user content, retrieved content, model output,
   tool arguments, tenant data, secrets, and downstream actions. Treat
   prompt-injection, tool confusion, data exfiltration, unsafe instructions, and
   provider/model changes as normal failure cases. Enforce authorization and
   validation outside the model; never rely on a prompt as the only control.
3. Establish an evaluation set from representative, permitted cases: normal,
   boundary, adversarial, refusal/safety, retrieval-miss, tool-failure, and
   previously escaped defects. State scoring method, reviewer/ground truth,
   pass threshold where justified, and what the set does not represent. Avoid
   claiming deterministic correctness from a few attractive examples.
4. Design the runtime controls: constrained tool schemas, output validation,
   confirmation or human review for consequential actions, timeouts/retries,
   fallback and disclosure, rate/cost limits, privacy-preserving telemetry,
   and version/prompt/retrieval provenance sufficient to diagnose regressions.
5. Verify the end-to-end user outcome and relevant abuse/failure cases in the
   available environment. Measure representative latency and cost only when
   their workload and limits are recorded. Re-run the relevant evaluation when
   changing model, prompt, retrieval corpus/indexing, tool contract, or policy.

## Handoff evidence

Return the model boundary, authority/oversight decision, evaluation method and
results, adversarial and failure cases exercised, model/provider/version and
configuration context, privacy limitations, cost/latency observations, and
unverified production behavior. Pair with `security`, `integration-contracts`,
`data-integrity`, `performance`, or `reliability-operations` as applicable.

## Stop conditions

Stop and escalate when a model would make an unapproved consequential decision,
cross a tenant or sensitive-data boundary without policy, invoke an unbounded
tool, lack a safe failure mode, or when the evaluation evidence is inadequate
for the claimed level of automation.
