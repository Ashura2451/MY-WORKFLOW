# Architecture

> Canonical truth artifact: intended architecture.

This document defines how the system is intended to work. It is technology-aware but implementation-independent.

## Conceptual Flow

```text
BUSINESS OWNER
  -> AIOS GOVERNANCE
  -> AIOS BRAIN
  -> CONTROL PLANE
  -> TASK CONTRACT
  -> ENGINEERING CAPABILITY LAYER
  -> EXECUTOR ADAPTER
  -> EXECUTOR
  -> REPOSITORY
  -> RESULT CONTRACT
  -> AIOS AUDIT
  -> PASS / REMEDIATE / ESCALATE
  -> CONVERGENCE
```

## Canonical Truth Model

List the three canonical truth artifacts and their authority.

## Information Classes

Distinguish truth, work state, evidence, and governance.

Classify optional project context such as `AGENTS.md`, build plans, progress trackers, library docs, UI tokens, UI rules, and UI registries. Do not let these become competing truth artifacts.

## Authority Boundaries

Define Business Owner, Architect + Auditor, and Executor authority.

## Core Domains

For each domain include purpose, responsibilities, inputs, outputs, dependencies, and non-responsibilities.

## Task Contract

Reference the canonical Task Contract and describe how objectives become bounded implementation work.

## Result Contract

Reference the canonical Result Contract and describe how implementation evidence returns for audit.

## Architectural Decision Contract

Describe how persistent technical decisions are recorded, assumed, ratified, superseded, rejected, or escalated.

## Risk Model

Describe risk using impact, blast radius, uncertainty, and irreversibility.

## Autonomy Model

Describe A0 Manual, A1 Assisted, A2 Closed Loop, and A3 Conditional Autonomy.

## Engineering Capability Layer

List required capabilities and how workflow selection adapts to objective risk.

Include runtime verification, independent review, capability discovery, and bounded remediation when the objective warrants them.

## Workflow Depth and Delivery Strategy

Describe any Prototype, Alpha, Beta, or GA routing guidance. Describe any Tracer Bullet, Skateboard, Facade, or Journey delivery strategy if it shapes implementation order. These are routing aids, not authority.

## Executor Adapter Strategy

Describe how executor-specific prompts remain thin views of the Task Contract.

If capabilities are packaged as Agent Skills, follow the Agent Skills compatibility policy and keep AIOS contracts as the protocol.

## Validation and Evidence

Describe how validation is selected, recorded, and audited.

## Bounded Remediation

Describe retry limits, escalation, and block behavior.

## Synchronization

Describe when truth, work state, evidence, and governance may be updated.

## Evolution Rules

Describe how the architecture remains simple, portable, and independent of any specific executor.
