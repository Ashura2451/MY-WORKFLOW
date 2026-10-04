# Engineering Capability Catalog

Capability definitions, stable names, actor projections, delivery status, and
routing metadata are owned by `aios_control.capabilities.CANONICAL_CAPABILITIES`.
Resolve or enumerate capabilities through `resolve_capability()` and
`available_capabilities()` rather than treating this document or an Agent Skill
directory as a second registry.

This document records the architectural boundary only:

- The runtime registry is the sole source for executable capability metadata.
- Planner and Executor instructions are rendered from the same definition.
- Agent Skills are optional packaging for capability guidance and progressive
  disclosure; they do not independently define routing or governance.
- New capability behavior belongs in the canonical registry and control-plane
  tests before it is exposed through another delivery format.
- The bounded remediation capability is defined in the canonical registry with an explicit retry
  budget. The capability discovery action remains a consent-gated research policy, not a
  second executable capability definition.

See [agent_skills_compatibility.md](agent_skills_compatibility.md) for the
packaging requirements.
