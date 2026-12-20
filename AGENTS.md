# AGENTS.md

## Project overview

ORCHESTRA is a portable, Markdown-first AI engineering governance and workflow
framework. It provides Planner/Executor instructions, handoff contracts,
skills, and generic truth templates; consumer projects keep canonical truth in
their own `.aios/` directory.

## Engineering workflow

Select capabilities according to the authorized outcome and actual risk,
not a fixed skill sequence. A clear, narrow correction may proceed directly
through implementation and focused verification. Consequential product or
architecture choices use the Planner; specialist skills are invoked only when
useful. Research is proportional to uncertainty and decision impact, using
current sources when facts may have changed. Meaningful UI work follows the
approved design pathway; ordinary UI corrections reuse existing direction.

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

- UI authority: preserve applicable approved compositions and existing
  product conventions. A project `DESIGN.md` is optional durable direction, not
  a prerequisite or automatic replacement for a newer approved proposal.
  Runtime styling/theme values belong in the consumer's actual platform system.
