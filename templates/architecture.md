# Architecture

> This document defines the intended architecture of the project.

It is the canonical architectural reference for both human engineers and AI systems.

Unlike `vision.md`, which explains **why** the project exists, this document explains **how the system is intended to work**.

Unlike `repo_truth.md`, which records the repository as it actually exists today, this document describes the intended end-state architecture.

It is technology-aware but implementation-independent.

The Architect (ChatGPT) reasons primarily from this document.

The Repository Inspector (GitHub Copilot) compares repository reality against this document.

---

# Purpose

Every software system naturally accumulates complexity.

Without architectural guidance, complexity eventually exceeds understanding.

This document exists to preserve architectural clarity over the lifetime of the project.

It defines:

• system boundaries

• domain ownership

• dependency rules

• runtime model

• integration philosophy

• extension strategy

• architectural constraints

Everything else should emerge naturally from these principles.

---

# Architectural Philosophy

The architecture follows several core beliefs.

## Architecture Exists To Reduce Complexity

Architecture is not documentation.

Architecture is not abstraction.

Architecture is not design patterns.

Architecture exists to make change easier.

Every architectural decision should reduce long-term engineering effort.

If an architectural change increases complexity without increasing capability, reconsider it.

---

## Canonical Ownership

Every responsibility has one owner.

Examples include:

Authentication

Authorization

Runtime

Execution

Persistence

Messaging

Caching

Configuration

Scheduling

Notifications

Reporting

Billing

Search

Background Jobs

Observability

Analytics

AI

Infrastructure

Ownership should be obvious.

If multiple owners appear, the repository should evolve toward one canonical implementation.

---

## Boundaries Before Layers

Think in domains.

Not folders.

Folders change.

Domains remain.

A good architecture survives refactoring because responsibilities remain clear.

---

## Repository Honesty

The repository should accurately communicate reality.

Production-looking code should not hide incomplete implementations.

Temporary work should be explicitly temporary.

Experimental work should remain visibly experimental.

Architecture should improve trust rather than appearance.

---

## Evolution Over Reinvention

Architecture is expected to evolve.

It should evolve through simplification.

Not replacement.

The preferred order is:

Delete

Merge

Simplify

Improve

Expand

Growth is the final option.

---

# System Context

Describe the system from a business perspective.

Examples:

Operator

↓

Application

↓

Core Domains

↓

Infrastructure

↓

External Services

↓

Persistence

↓

Reporting

The objective is understanding.

Not implementation detail.

---

# Domain Model

Identify the major domains.

Every project should define its own domains.

Each domain should contain:

Purpose

Responsibilities

Inputs

Outputs

Dependencies

Explicit Non-Responsibilities

Example:

## Runtime

Purpose

Coordinates application execution.

Responsibilities

Lifecycle.

Startup.

Shutdown.

State transitions.

Scheduling.

Health.

Depends On

Configuration.

Execution.

Infrastructure.

Must Not Own

Business logic.

Persistence.

Broker implementations.

Reporting.

Repeat for every major domain.

---

# Domain Communication

Describe how domains interact.

Communication should be intentional.

Questions to answer:

Can this domain call that domain?

Should communication be synchronous?

Should events be used?

Should commands be used?

Should state be shared?

Should ownership be transferred?

Hidden coupling should be avoided.

---

# Runtime Architecture

Describe the intended runtime.

Document:

Entry point.

Initialization.

Configuration loading.

Dependency creation.

Lifecycle.

Background workers.

Graceful shutdown.

Health monitoring.

Recovery.

Avoid implementation details.

Focus on architecture.

---

# Data Architecture

Describe:

Sources of truth.

Persistence strategy.

Caching strategy.

Consistency expectations.

Migration philosophy.

Backup strategy.

Retention philosophy.

Data ownership.

Avoid schema details.

Those belong elsewhere.

---

# Dependency Rules

Dependencies should always point toward stable abstractions.

Rules should answer questions like:

Can Runtime depend on Execution?

Can Execution depend on Reporting?

Can Infrastructure depend on Business Logic?

Can UI depend directly on Persistence?

Document these rules explicitly.

They become architectural guardrails.

---

# Integration Philosophy

External systems should be isolated behind clear boundaries.

Examples include:

Databases.

Payment providers.

Broker APIs.

Authentication providers.

Email.

Storage.

Message queues.

AI providers.

Every integration should have one canonical owner.

---

# Extension Strategy

The architecture should encourage controlled evolution.

When new capability is required:

First determine whether an existing domain should own it.

Only introduce a new domain when ownership genuinely cannot fit within the current model.

New domains should reduce complexity.

Not relocate it.

---

# Error Philosophy

Errors are part of architecture.

Document:

Propagation.

Recovery.

Retry strategy.

Observability.

Logging.

User visibility.

Fail-safe behaviour.

Architecture should assume failure rather than perfect execution.

---

# Security Philosophy

Security should be architectural rather than reactive.

Examples:

Least privilege.

Secure defaults.

Explicit trust boundaries.

Input validation.

Secrets management.

Auditability.

Sensitive operations.

Never rely on individual developers remembering security.

The architecture should naturally encourage secure behaviour.

---

# Performance Philosophy

Performance should be intentional.

Optimize only when:

Measured.

Observable.

Business relevant.

Avoid speculative optimization.

Clarity is generally more valuable than micro-optimization.

---

# Testing Philosophy

Testing should mirror architectural boundaries.

Prefer testing behaviour over implementation.

Critical paths should receive the highest confidence.

Fast feedback is preferable to exhaustive feedback during development.

Validation should scale with risk.

---

# Evolution Strategy

Architecture should improve continuously.

The preferred improvement order is:

Reduce ambiguity.

Clarify ownership.

Remove duplication.

Strengthen validation.

Improve observability.

Simplify dependencies.

Expand capability.

This ordering prevents uncontrolled architectural growth.

---

# Architectural Constraints

Unless explicitly approved:

Do not introduce new architectural layers.

Do not introduce duplicate ownership.

Do not introduce speculative abstractions.

Do not create compatibility layers without an exit strategy.

Do not fragment runtime ownership.

Do not hide production truth.

These constraints apply to every implementation.

---

# Relationship To Repository Truth

This document describes the intended architecture.

`repo_truth.md` describes observed reality.

Differences between the two represent architectural drift.

Architectural drift is expected.

Ignoring architectural drift is not.

The Architect is responsible for deciding when drift should be corrected.

---

# Final Principle

Architecture is successful when engineers can understand, modify, validate, and extend the system with confidence.

If understanding requires tribal knowledge, the architecture has failed.

The best architecture is not the most sophisticated.

It is the one that makes the correct engineering decision the easiest decision.