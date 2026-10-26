# Engineering Capability Catalog

Capability names and activation guidance are canonically authored in the
`skills/` tree. There is no executable registry or deterministic router.
Detailed reusable behavior is copied, after review, into a consumer's local
`.orchestra/skills/` tree.

This document records the architectural boundary only:

- Skill frontmatter is the source for activation conditions and responsibility.
- Planner packets identify capabilities by name. Executors resolve them from
  local `.orchestra/skills/` without global discovery.
- Supporting files are loaded progressively only when the selected skill needs
  them; no packet carries duplicate skill bodies.
- Characteristic-based selection adds focused design, security, shared-surface,
  data-integrity, release, domain-research, and performance guidance only when
  the objective signals those concerns.
- Audit, remediation, convergence, and handoff remain role procedures in
  `PLANNER.md`, `EXECUTOR.md`, `HANDOFF.md`, and the core workflow skills rather
  than separate runtime capabilities.

See [agent_skills_compatibility.md](agent_skills_compatibility.md) for the
packaging requirements.
