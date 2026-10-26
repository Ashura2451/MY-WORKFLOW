# Agent Skills Compatibility

AIOS can expose selected capabilities as Agent Skills when doing so improves reuse or executor portability.

Agent Skills packaging is optional convenience, not the capability boundary.
Every skill's `SKILL.md` must remain understandable when copied into a prompt,
attached as Markdown, or read directly from a repository by an environment
that has no native skill discovery. Relative references and support files must
remain accessible through ordinary file operations or explicit manual supply.

Slash-prefixed labels such as `/architect` or `/check` are optional workflow
shorthand, not required tool-call syntax. A host may invoke the same capability
with plain language or another interface. Optional metadata such as
`allowed-tools` may describe a client's hints, but a skill must never require
those names; map each requested action to the capabilities actually available
and report missing capabilities honestly.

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

