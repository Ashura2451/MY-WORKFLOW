# Engineering Capability Catalog

Capability identifiers, risk/applicability metadata, and project-local context
paths are owned by `aios_control.capabilities.CANONICAL_CAPABILITIES`. Detailed
reusable behavior is canonically authored in `skills/` and copied completely
into a consumer's generated `.orchestra/skills/` tree. The snapshot manifest
records hashes; it is not an independent authority.

This document records the architectural boundary only:

- The runtime registry is the source for capability identity, applicability,
  routing metadata, and local material paths.
- Full skill behavior and support files are canonically authored in this
  repository's `skills/` tree and materialized byte-for-byte into consumer
  context; they are not lossy packet projections.
- Planner packets identify capabilities by name. Executors resolve them from
  local `.orchestra/skills/` without global discovery.
- Tests verify every registry context path exists in the canonical generated
  source set.
- Characteristic-based routing adds focused security, shared-surface impact,
  data-integrity, release, domain-research, and performance guidance only when
  the objective signals those concerns. The names are routing metadata; the
  selected skill's full material is loaded from `.orchestra/`.
- The bounded remediation capability is defined in the canonical registry with an explicit retry
  budget. The capability discovery action remains a consent-gated research policy, not a
  second executable capability definition.

See [agent_skills_compatibility.md](agent_skills_compatibility.md) for the
packaging requirements.
