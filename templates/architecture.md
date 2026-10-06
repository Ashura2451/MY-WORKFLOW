# Architecture

> Canonical truth artifact: intended architecture.
> Initialization status: UNINITIALIZED TEMPLATE.
> This file is not authoritative project truth until the placeholders below are
> replaced with project-specific content reviewed under the project's
> architecture governance.

Describe the architecture of this project, not the tools or framework used to
govern its development. Record intended boundaries and decisions; use
`.aios/repo_truth.md` for observed implementation facts.

## System Purpose and Boundaries

State the system's architectural scope, external boundaries, and principal
constraints. Identify adjacent systems that are outside this project's
ownership.

## Components and Responsibilities

For each major component, describe its responsibility, inputs, outputs,
dependencies, and explicit non-responsibilities.

## Data Ownership and Flow

Describe important data entities, their sources of authority, ownership,
lifecycle, and movement between components or external systems.

## Interfaces and Integrations

Describe internal and external interfaces, protocols, integration
responsibilities, and relevant failure boundaries.

## Invariants and Security Boundaries

Record properties that must remain true, trust boundaries, authorization
responsibilities, and security or privacy constraints.

## Runtime and Operations

Describe deployment/runtime topology, availability and performance constraints,
observability, recovery, and operational ownership as applicable.

## Dependencies and Compatibility

List load-bearing external dependencies and compatibility commitments. Explain
important versioning, upgrade, or deprecation constraints.

## Architecture Decisions and Evolution

Link or summarize material decisions, their status, rationale, and consequences.
Record migration constraints and transition strategies when they affect the
architecture.

## Open Questions

List unresolved architectural facts or decisions, their owner, and what evidence
or decision would resolve them. Do not present assumptions as established
architecture.
