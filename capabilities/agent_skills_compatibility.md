# Agent Skills Compatibility

AIOS can expose selected capabilities as Agent Skills when doing so improves reuse or executor portability.

## Required Compatibility

When a capability is implemented as a skill:

- Use a directory whose name matches the skill `name`.
- Include `SKILL.md`.
- Use YAML frontmatter.
- Include required `name` and `description` fields.
- Keep `name` lowercase with letters, numbers, and hyphens only.
- Keep `name` 1–64 characters, without leading, trailing, or consecutive
  hyphens, and make it match the containing directory.
- Keep the description specific enough for agents to activate the skill correctly.
- Keep the main `SKILL.md` under 500 lines where practical; put detailed
  references one level below the skill and load them only when needed.
- Use optional `scripts/`, `references/`, and `assets/` only when they reduce common-path context.
- Prefer progressive disclosure: short metadata, concise `SKILL.md`, and extra files loaded only when needed.
- Validate with `skills-ref validate` or equivalent tooling when available.

## AIOS Rule

The skill format is packaging. AIOS contracts and governance remain the protocol.

Do not create a competing skill format without an architectural decision.

