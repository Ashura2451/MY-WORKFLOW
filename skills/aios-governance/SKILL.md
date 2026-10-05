---
name: aios-governance
description: Enforce AIOS authority, risk, autonomy, gates, escalation, and convergence decisions. Use for any objective that requires governance control or routing.
---

# AIOS Governance

This skill governs the workflow, not the implementation details.

## Responsibilities

- establish authority boundaries
- classify work and select risk
- determine autonomy level
- route tasks to the correct capability
- enforce truth and architecture gates
- escalate when risk or remediation bounds are exceeded
- decide when to remediate, pass, or escalate

## Inputs

- objective and project truth supplied in the conversation
- repository facts transported by the human in an EvidencePacket or ResultPacket
- scope and acceptance criteria
- risk assessment and autonomy status

## Outputs

- task routing decision
- gate status
- escalation recommendation
- synchronization decision

## Guardrails

- governance is the authority layer, not a duplicate of engineering workflow steps
- the Planner reasons from supplied truth and transported evidence only; it
  cannot inspect or mutate the consumer repository
- when repository facts are missing, request a bounded EvidencePacket through
  the human and Executor rather than attempting direct inspection
- no engineering capability can redefine business truth or architecture by execution alone
- all decisions should be evidence-based and traceable
