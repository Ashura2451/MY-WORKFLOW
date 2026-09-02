# AGENTS.md

## Project overview

MY-WORKFLOW is a portable AI engineering governance and workflow package. It keeps the canonical truth in `.aios/vision.md`, `.aios/architecture.md`, and `.aios/repo_truth.md` and routes work through risk-aware AIOS governance.

## Engineering workflow

Use the workflow in the order required by the objective:

`scope -> audit -> architect -> develop -> check -> test -> debug -> document -> sync`

The workflow remains adaptive; not every task requires every step.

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
