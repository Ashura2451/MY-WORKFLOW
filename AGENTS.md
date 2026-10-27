# AGENTS.md

## Project overview

ORCHESTRA is a portable, Markdown-first AI engineering governance and workflow
framework. It provides Planner/Executor instructions, handoff contracts,
skills, and generic truth templates; consumer projects keep canonical truth in
their own `.aios/` directory.

## Engineering workflow

Use the workflow in the order required by the objective:

`idea -> scope -> audit -> architect -> design -> develop -> check verify -> test -> check review -> document -> sync`

The workflow remains adaptive; not every task requires every step. UI work requires a design pass when the task materially affects presentation, layout, or screen behavior.

## Governing rules

- Keep canonical truth as the only authoritative architecture and repository reality sources.
- Treat `AGENTS.md` as project context, not source truth.
- Preserve executor independence and avoid vendor-specific branching.
- Under the consumer policy, `.aios/**`, `.orchestra/**`, the selected
  ORCHESTRA-installed entrypoint, and selected native skills directory are
  local-only and must never be committed; follow `INSTALL.md` for safe ignore
  and tracked-path checks.
- Use the real repository test stack when validating changes.
- Prefer small, evidence-backed changes over broad rewrites.

## Validation

- review Markdown links, packet examples, and skill frontmatter;
- perform the consumer project's own checks when installing or updating;
- run `git diff --check` for repository changes.

## Current state

This framework repo contains Planner and Executor Markdown, contracts,
governance docs, install/update guidance, compatibility pointers, templates,
and Agent Skills under `skills/`. It does not maintain a consumer-style
`.aios/`; consumer projects own their canonical truth files.

- Design system: build all UI to `DESIGN.md` (art direction and the product build mandate); token values live in the project styling system.
