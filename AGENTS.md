# AGENTS.md

## Project overview

ORCHESTRA is a portable, Markdown-first AI engineering governance and workflow
framework. It provides Planner/Executor instructions, handoff contracts,
skills, and generic truth templates; consumer projects keep canonical truth in
their own `.aios/` directory.

## Engineering workflow

Use the workflow in the order required by the objective:

`idea -> scope -> audit -> architect -> design -> develop -> check verify -> test -> check review -> document -> sync`

The workflow remains adaptive; not every task requires every step, but every
task requires a proportionate research pass. Material UI work requires design
research before implementation even when `DESIGN.md` exists; smaller UI
corrections use focused research without full design ceremony.

## Governing rules

- Keep canonical truth as the only authoritative architecture and repository reality sources.
- Treat `AGENTS.md` as project context, not source truth.
- Preserve Executor independence: an approved outcome gives it ordinary
  technical autonomy without requiring routine Planner approval or a separate
  assignment for each implementation component.
- Use Outcome Briefs and Completion Reports as the default human handoff; keep
  product-fitness review optional and proportional.
- Treat complete relevant user journeys, failure recovery, and actual observed
  evidence as the acceptance center; do not equate tests or status codes with
  product fitness.
- Avoid vendor-specific branching.
- Under the consumer policy, known AI-specific consumer setup is local-only;
  follow `INSTALL.md` for the authoritative ignore rules and tracked-path
  checks. This framework checkout retains its own distribution sources.
- Use the real repository test stack when validating changes.
- Prefer small, evidence-backed changes over broad rewrites.

## Validation

- review Markdown links, handoff examples, and skill frontmatter;
- perform the consumer project's own checks when installing or updating;
- run `git diff --check` for repository changes.
- maintainers may run `bash scripts/validate_repository.sh --self-test` for
  the consolidated local structural and contract validation; this repository
  does not add CI workflows for that check.

## Current state

This framework repo contains Planner and Executor Markdown, contracts,
governance docs, install/update guidance, compatibility pointers, templates,
and Agent Skills under `skills/`. It does not maintain a consumer-style
`.aios/`; consumer projects own their canonical truth files.

- Design system: build all UI to `DESIGN.md` (art direction and the product build mandate); token values live in the project styling system.
