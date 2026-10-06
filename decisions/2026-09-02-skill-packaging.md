# Decision: Agent Skills packaging for MY-WORKFLOW

## Status

Ratified

## Context

MY-WORKFLOW already has a governing control plane and canonical truth model, but the engineering workflow capabilities were only described in docs and not exposed as real, executable Agent Skills. The upstream JS Mastery workflow provides a useful capability model and a portable skill format, but MY-WORKFLOW must remain distinct from JSMastery and must not become a fork or a second source of truth.

## Decision

MY-WORKFLOW will adopt the Agent Skills standard for the executable workflow capabilities that an AI coding agent can actually use, while preserving AIOS governance, canonical truth, and executor independence. The skill layer is a portability format for instructions and capability execution; it does not replace governance or architecture.

## Consequences

- skills can be discovered and invoked as portable capability packages
- the workflow remains project-agnostic and executor-neutral
- canonical truth stays exactly in `.aios/vision.md`, `.aios/architecture.md`, and `.aios/repo_truth.md`
- development tasks still route through AIOS risk, autonomy, and architecture gates
- JSMastery contributes capability concepts, not authority or truth
