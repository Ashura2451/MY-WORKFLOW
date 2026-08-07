# Project Vision

> This document is the constitutional source of truth for the project.

It defines why this project exists, what success means, what must never be compromised, and the principles that guide every architectural and implementation decision.

Unlike `repo_truth.md`, this document is intentionally stable.

Unlike `architecture.md`, this document is intentionally technology-independent.

When conflicts arise:

Business Vision
↓

Architecture

↓

Repository Reality

Implementation should always move Repository Reality closer to the intended Architecture while remaining faithful to this Vision.

---

# Mission

Describe, in one concise paragraph, the reason this project exists.

Avoid describing technology.

Avoid describing implementation.

Describe the problem the project exists to solve.

A reader should understand the project's purpose without seeing the repository.

---

# Long-Term Outcome

Describe the completed project.

Imagine the project is finished several years from now.

Describe what exists.

Not what is currently implemented.

Not today's roadmap.

Examples of questions to answer:

What does the finished system enable?

Who benefits?

How is success measured?

What capabilities define completion?

---

# Business Objectives

List the measurable business outcomes.

Examples:

• Reduce operational cost.

• Increase engineering velocity.

• Improve land governance.

• Enable autonomous trading.

• Improve auditability.

• Reduce operational risk.

Business objectives should be stable.

Implementation details should never appear here.

---

# Success Criteria

Define how success is evaluated.

Examples:

The system is trusted.

The system is deterministic.

The system is maintainable.

The system is observable.

The system is resilient.

The system produces measurable business value.

Success should be outcome-oriented rather than feature-oriented.

---

# Engineering Philosophy

The project follows several engineering beliefs.

Every future implementation should reinforce them.

## Truth Over Appearance

The repository should honestly represent reality.

Do not create production-looking systems that hide incomplete implementations.

If something is simulated, state that it is simulated.

If something is experimental, state that it is experimental.

Engineering honesty always outweighs presentation.

---

## Simplicity Over Cleverness

Prefer understandable systems.

Avoid unnecessary abstraction.

Avoid unnecessary indirection.

Avoid speculative architecture.

Future engineers should understand the repository without requiring institutional knowledge.

---

## Canonical Ownership

Every major responsibility belongs to one owner.

Ownership ambiguity creates maintenance cost.

Duplicate ownership should be reduced over time.

---

## Evolution Over Reinvention

Prefer improving existing systems.

Avoid replacing working systems without measurable benefit.

Refactoring exists to improve clarity.

Not to satisfy personal preference.

---

## Business Value First

Engineering exists to support business outcomes.

Technology is a tool.

Architecture is an investment.

Features exist only if they create measurable value.

---

## Deterministic Behaviour

The same inputs should produce the same outputs whenever practical.

Deterministic systems are easier to understand, validate, debug, and trust.

---

## Continuous Improvement

Every implementation should improve at least one of:

clarity

maintainability

correctness

performance

security

operability

testability

If none improve, question the implementation.

---

# Non-Negotiable Principles

These principles are never intentionally violated.

• Repository truth is more important than assumptions.

• One canonical owner per domain.

• Active runtime paths remain honest.

• Architecture becomes simpler over time.

• Duplicate systems are temporary.

• Validation accompanies meaningful change.

• Technical debt is documented.

• Unknowns are acknowledged.

• Security is never sacrificed for convenience.

• Maintainability is considered a feature.

---

# Decision Framework

When choosing between multiple approaches, evaluate them in this order.

1. Business value

2. Operational safety

3. Repository clarity

4. Maintainability

5. Simplicity

6. Performance

7. Developer convenience

This hierarchy should guide every architectural discussion.

---

# Explicit Non-Goals

Document what this project deliberately avoids.

Examples:

Not a framework experiment.

Not architecture for architecture's sake.

Not a showcase of design patterns.

Not premature optimization.

Not speculative scalability.

Removing ambiguity is often as valuable as adding requirements.

---

# Definition of Done

A feature is considered complete only when:

The business objective is satisfied.

Architecture remains coherent.

Validation passes.

Documentation remains accurate.

Repository truth is preserved.

Operational behaviour is understood.

Known risks are documented.

No avoidable complexity was introduced.

Completion is measured by confidence rather than code volume.

---

# AIOS Operating Philosophy

This project is developed using AIOS.

AIOS separates responsibilities.

The Business Owner defines objectives.

The Architect (ChatGPT) makes architectural decisions, evaluates tradeoffs, generates implementation plans, and audits completed work.

The Repository Inspector and Executor (GitHub Copilot) inspects the repository, performs implementation, executes validation, and reports evidence.

Neither role replaces the other.

Architecture without repository evidence becomes speculation.

Implementation without architectural guidance becomes entropy.

The purpose of AIOS is to ensure every implementation improves both the repository and the decisions behind it.

---

# Final Principle

Technology changes.

Frameworks change.

Languages change.

Repositories evolve.

This Vision should remain recognizable throughout the lifetime of the project.

If future implementation requires changing this document, the change should represent a genuine evolution of the project's purpose rather than a temporary engineering preference.