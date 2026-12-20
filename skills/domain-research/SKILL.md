---
name: domain-research
description: Perform bounded, decision-oriented research for unfamiliar, regulated, safety-sensitive, or specialized domains before implementation assumptions become project truth.
---

# Domain research capability

The Planner owns domain and planning research from supplied project truth and
transported evidence. The Executor independently inspects repository and technical evidence
proportionately for every assignment, and performs focused external research
when a material decision requires changing or specialist information; Planner
research does not substitute for this evidence-based judgment.
When the Outcome Brief requests domain evidence, the Executor researches that bounded
question as part of its independent pass and returns actual sources and
limitations. External research is not repository truth and must never be
promoted into `.aios/` without repository evidence and appropriate approval.

If research produces code or tests, preserve identifiers that establish
experimental identity and reproducibility in the isolated research artifact.
Do not treat that identity as the responsibility of reusable production code or
copy research-named modules into the application without reconsidering the
production boundary and interface.

## Procedure

1. State the decision the research must support, the minimum facts needed, and
   the consequence of being wrong. Separate questions that require Business
   Owner policy from questions that authoritative research can answer.
2. Prefer current primary sources: law/regulator or contract for obligations,
   standard owner for a standard, product owner documentation for an
   integration, and peer-reviewed or authoritative operational guidance when
   relevant. Record source, publication or retrieval date/context, relevant
   finding, applicability, limitation, and unresolved uncertainty. Do not
   create a ceremonial URL list attached to a preselected answer.
3. Check whether a finding is jurisdiction-, version-, role-, or workflow-
   specific and seek corroboration for consequential claims. When sources
   conflict, state the conflict and why one source is more applicable; do not
   average contradictory advice into invented certainty.
4. Translate only supported findings into candidate requirements, invariants,
   risks, acceptance evidence, or questions for the Planner. Compare
   materially different approaches when the decision is consequential and
   evaluate workflow, safety, compliance, interoperability, data, security,
   and acceptance implications.
5. Return `EXTERNAL RESEARCH`, not `FACT FROM REPOSITORY`. The Planner decides
   whether the result is sufficient to execute, needs Business Owner authority,
   or remains a blocker.

## Stop condition

Stop when the load-bearing uncertainty is reduced enough to support the next
decision or when a required legal, policy, safety, or business authority is
not available. Do not keep researching after the decision is supportable.
