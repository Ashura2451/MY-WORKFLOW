# Agent Skills Compatibility

AIOS can expose selected capabilities as Agent Skills when doing so improves reuse or executor portability.

## Required Compatibility

When a capability is implemented as a skill:

- Use a directory whose name matches the skill `name`.
- Include `SKILL.md`.
- Use YAML frontmatter.
- Include required `name` and `description` fields.
- Keep `name` lowercase with letters, numbers, and hyphens only.
- Keep the description specific enough for agents to activate the skill correctly.
- Use optional `scripts/`, `references/`, and `assets/` only when they reduce common-path context.
- Prefer progressive disclosure: short metadata, concise `SKILL.md`, and extra files loaded only when needed.
- Validate with `skills-ref validate` or equivalent tooling when available.

## AIOS Rule

The skill format is packaging. AIOS contracts and governance remain the protocol.

Do not create a competing skill format without an architectural decision.

