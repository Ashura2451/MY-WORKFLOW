# AGENTS.md

## Project overview

ORCHESTRA is a portable AI engineering governance and workflow package. It
provides generic truth templates and generated Executor context for consumer
projects; consumer projects keep their canonical truth in their own `.aios/`
directory.

## Engineering workflow

Use the workflow in the order required by the objective:

`idea -> scope -> audit -> architect -> design -> develop -> check verify -> test -> check review -> document -> sync`

The workflow remains adaptive; not every task requires every step. UI work requires a design pass when the task materially affects presentation, layout, or screen behavior.

## Governing rules

- Keep canonical truth as the only authoritative architecture and repository reality sources.
- Treat `AGENTS.md` as project context, not source truth.
- Preserve executor independence and avoid vendor-specific branching.
- Use the real repository test stack when validating changes.
- Prefer small, evidence-backed changes over broad rewrites.

## Build and validation

- `python3 -m unittest discover -v`
- `bash scripts/validate_aios_v2.sh`
- `git diff --check`

## Current state

This framework repo contains generic consumer-truth templates, generated
Executor context sources, governance docs, proof tooling, and Agent Skills
under `skills/`. It does not maintain a consumer-style `.aios/`; consumer
projects own their canonical truth files.

- Design system: build all UI to `DESIGN.md` (art direction and the product build mandate); token values live in the project styling system.
