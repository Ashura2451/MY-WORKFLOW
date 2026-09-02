# AGENTS.md

## Project overview

MY-WORKFLOW is a portable AI engineering governance and workflow package. It keeps the canonical truth in `.aios/vision.md`, `.aios/architecture.md`, and `.aios/repo_truth.md` and routes work through risk-aware AIOS governance.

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

This repo currently contains the AIOS control plane, canonical truth artifacts, governance docs, and real Agent Skills under `skills/`.

- Design system: build all UI to `DESIGN.md` (art direction and the product build mandate); token values live in the project styling system.
