# Decision: Agent Skills packaging for MY-WORKFLOW

## Status

Ratified

## Context

MY-WORKFLOW had a governing Markdown model, but its engineering workflow
capabilities were not exposed as portable Agent Skills. The upstream JS Mastery
workflow provides a useful capability model and a portable skill format, but
MY-WORKFLOW must remain distinct from JSMastery and must not become a fork or a
second source of truth.

## Decision

MY-WORKFLOW will adopt the Agent Skills standard for portable workflow
instructions that an AI coding agent can actually use, while preserving
Markdown governance, canonical truth, and Executor independence. The skill
layer is a portability format for instructions; it does not replace governance
or architecture.

## Consequences

- skills can be discovered and loaded as portable capability packages
- the workflow remains project-agnostic and executor-neutral
- canonical truth stays exactly in `.aios/vision.md`, `.aios/architecture.md`, and `.aios/repo_truth.md`
- development tasks still apply Markdown risk, autonomy, and architecture gates
- JSMastery contributes capability concepts, not authority or truth
