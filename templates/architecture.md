# Architecture

> Canonical truth artifact: intended architecture.
> Initialization status: UNINITIALIZED TEMPLATE.
> This file is not authoritative project truth until the placeholders below are
> replaced with project-specific Architect / Auditor approved content.

This document defines how the system is intended to work. It is technology-aware but implementation-independent.

## Conceptual Flow

```text
BUSINESS OWNER
  -> PLANNER / EXPERT
  -> AIOS CONTROL PLANE
  -> CANONICAL CAPABILITY SELECTION
  -> EXECUTION PACKET
  -> EXECUTOR ADAPTER / CODING AGENT
  -> REPOSITORY
  -> RESULT PACKET
  -> PLANNER / AUDITOR
  -> PASS / REMEDIATE / ESCALATE
  -> CONVERGENCE
```

## Canonical Truth Model

List the three canonical truth artifacts and their authority.

## Information Classes

Distinguish truth, work state, evidence, and governance.

Classify optional project context such as `AGENTS.md`, build plans, progress trackers, library docs, UI tokens, UI rules, and UI registries. Do not let these become competing truth artifacts.

## Authority Boundaries

Define Business Owner, Architect + Auditor, and Executor authority. The Planner
is a chat-based reasoning role with no direct consumer-repository access and
must not use repository, shell, Git, package, build, test, runtime, filesystem,
IDE, or coding-agent tools to inspect or operate on the repository. Tool
availability never changes this boundary. The human transports bounded
Evidence Requests to the repository-capable Executor and returns its
EvidencePackets to the Planner. The Executor alone inspects and changes
repository files, including applying and validating authorized Truth Sync
Instructions. The Planner never directly modifies or synchronizes `.aios`
truth.

## Core Domains

For each domain include purpose, responsibilities, inputs, outputs, dependencies, and non-responsibilities.

## Internal Task Contract and Execution Packet

Reference the internal typed Task Contract and explain how it renders into one
Execution Packet. The packet, not the Task Contract, is the Planner-to-Executor
human transfer boundary.

## Internal Result Contract and Result Packet

Reference the internal typed Result Contract and explain how it returns through
one Result Packet for Planner / Auditor review.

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

Describe how the adapter consumes the provider-neutral Execution Packet and
returns explicit capability acknowledgements before execution proceeds.

Describe the central runtime versus generated project `.orchestra/` working
context and project `.aios/` truth boundary. `orchestra sync` must preserve
locally modified generated files and never modify project truth.

If capabilities are packaged as Agent Skills, follow the Agent Skills compatibility policy and keep AIOS contracts as the protocol.

## Validation and Evidence

Describe how validation is selected, recorded, and audited.

## Bounded Remediation

Describe retry limits, escalation, and block behavior.

## Synchronization

Describe when truth, work state, evidence, and governance may be updated.

## Evolution Rules

Describe how the architecture remains simple, portable, and independent of any specific executor.
