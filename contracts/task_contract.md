# Outcome Brief Contract

This file retains the historical `task_contract.md` path for compatible
installations. The active contract is the lightweight Outcome Brief described
in [HANDOFF.md](../HANDOFF.md). It is a human-readable planning aid, not a
runtime schema or a requirement to split implementation into technical tasks.

The Outcome ID provides traceability only. It does not prescribe permanent
source names, package structure, test modules, or component boundaries; those
follow the enduring responsibility and the repository's architecture.

## Required reasoning

For meaningful work, the Planner records enough of the following to make the
outcome executable and safe. Omit fields that are genuinely not applicable and
say why:

- Outcome ID and intended user/system capability.
- Problem, do-nothing consequence, and current supplied truth.
- Explicit requirements and essential implied requirements.
- Critical journeys, actors, roles, permissions, states, failure paths, and
  affected unchanged consumers where relevant.
- Approved scope, exclusions, dependencies, constraints, and authorization.
- Acceptance criteria expressed as observable outcomes, not implementation
  components or test counts.
- Planner research with sources/provenance, findings applied, limitations,
  and remaining uncertainty.
- Alternatives, decision criteria, recommendation, and decision state for
  material technical or product choices.
- When a load-bearing architecture decision matters, use the decision states
  and authorization rules in
  [architectural_decision_contract.md](architectural_decision_contract.md).
- Required capability hints and Executor research questions.
- Risks, rollback/recovery expectations, stop conditions, and any authorized
  local-truth update.
- Source revision/freshness and a stale-handoff check.

## Product-gap challenge

Before narrowing the brief, ask what could cause the intended outcome to fail
even if the explicit feature list were implemented. Consider users, roles,
permissions, complete journeys, invalid/repeat/cancelled actions, persistence,
data quality, integrations, recovery, security/privacy, accessibility,
operations, and domain-specific obligations as applicable. Classify findings
as explicit, essential implied, research-supported recommendation, assumption,
optional enhancement, or out of scope. Do not silently turn optional work into
approved scope.

## Decisions and proportionality

For consequential decisions, compare a baseline and substantively different
alternatives using relevant criteria such as correctness, user value,
security, reliability, maintenance, compatibility, cost, scalability,
operability, reversibility, and time. Do not invent numerical scores. Mark a
load-bearing decision `DECIDED`, `ASSUMED`, `UNKNOWN`, or `CONFLICTED`;
`UNKNOWN` and `CONFLICTED` stop implementation or become a bounded research
outcome unless the Executor can safely resolve them within existing authority.

One brief should normally cover the complete user-visible or operational
outcome across all layers. Split only for an independent valuable outcome,
consequential authorization, unavailable dependency, material scope change,
hard context limit, or safety/recovery boundary. Preserve the parent outcome,
shared criteria, settled decisions, and remaining work when a split occurs.

The research pass is always proportionate. A tiny correction needs focused
context review; unfamiliar, regulated, safety-critical, or consequential work
needs enough research to support a responsible recommendation. Every brief
should give the Executor room to investigate ordinary technical dependencies.
It must not prescribe a coding sequence or require routine Planner approval.

## Local truth boundary

The Planner may specify an authorized truth-sync instruction but does not edit
consumer truth. The Executor maintains affected sections of:

- `.aios/vision.md` — approved business intent;
- `.aios/architecture.md` — intended architecture and ratified decisions;
- `.aios/repo_truth.md` — observed repository reality, validation, and
  contradictions.

`.orchestra/` is operational context, not truth. Consumer `.aios/` and
`.orchestra/` remain local-only and are not committed, uploaded, or distributed
by the framework.

## Outcome Brief template

Use the copyable template in [HANDOFF.md](../HANDOFF.md). A direct low-risk
assignment may use a short objective, success check, relevant context, and
stop condition instead of this full format.
