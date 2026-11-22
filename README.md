# ORCHESTRA

ORCHESTRA is a vendor-neutral, Markdown-first operating framework for a
human-mediated workflow between a Business Owner, a Planner, and an Executor.

```text
Business Owner → Planner → Outcome Brief → Executor → Completion Report
       ↑                                                ↓
       └──────── optional product-fitness review ───────┘
```

It is not an orchestration service, agent runtime, scheduler, CLI, or shared
memory system. No Python package, database, server, background process, or
framework dependency is required.

## Roles

The Planner is a substantive product and engineering partner. It researches
the relevant domain, protects novice owners from important omissions, compares
meaningful alternatives, defines complete outcome-level acceptance, and
produces an Outcome Brief. It does not inspect the consumer repository or
supervise routine coding.

The Executor is any repository-capable model and host. It independently
inspects the real repository, researches technical questions, owns ordinary
implementation decisions, completes the approved outcome across layers,
verifies relevant user journeys, maintains local truth, and returns a factual
Completion Report. It does not need Planner approval for routine debugging,
refactoring, or technical completion.

The Business Owner manually transfers Markdown between environments and keeps
authority over product intent, commercial choices, material risk, and
consequential authorization. A Planner review is optional/proportional except
where the owner requests a product-fitness review at an important boundary.

## Start a project

1. In the consumer repository, follow [INSTALL.md](INSTALL.md) once. It
   installs the selected Executor context and skills, initializes missing
   `.aios/` templates, and applies the local-only AI setup policy without
   overwriting owner-authored files. Fresh templates are scaffolding, not evidence of approved intent, architecture, or repository reality.
2. Give [PLANNER.md](PLANNER.md) to a conversational AI and provide approved
   `.aios/` truth or other evidence relevant to the outcome.
3. Ask the Planner for an Outcome Brief, or send a clear trivial task directly
   to the Executor.
4. Copy the brief into the selected Executor environment.
5. Receive a Completion Report. Request Planner product-fitness review only
   when its risk or business significance justifies it.

## Framework source layout

- [PLANNER.md](PLANNER.md): standalone Planner/product-intelligence guidance.
- [EXECUTOR.md](EXECUTOR.md): repository-capable implementation guidance.
- [HANDOFF.md](HANDOFF.md): Outcome Brief, Completion Report, and optional
  evidence formats.
- [contracts/](contracts/): human-readable outcome, acceptance, and decision
  contracts.
- [governance/](governance/): authority, risk, context, workflow, and
  qualification guidance.
- [skills/](skills/): progressive-disclosure specialist procedures.
- [templates/](templates/): generic `.aios/` truth scaffolding only.
- [compatibility/](compatibility/): optional native-entrypoint projections.

Manual Markdown delivery is the complete fallback. Native entrypoints and
Agent Skills are conveniences, never universal requirements. The framework
retains its distributable source assets; consumer `.aios/`, `.orchestra/`, and
known AI-specific setup remain local-only under [INSTALL.md](INSTALL.md).

## Proportional verification

Every task receives a proportionate research pass, but not every task needs
every skill. Meaningful outcomes verify complete relevant journeys, including
persistence, authorization, error/recovery, and rendered behavior when
applicable. Agentic testing may use browser, mobile, accessibility, API,
integration, visual, data-integrity, security, performance, reliability, or
AI-product tools available in the host. No particular vendor or test framework
is required. Missing capability is `BLOCKED` or `NOT VERIFIED`, never an
invented pass.

Prefer deterministic regression checks, compact results, reusable journeys,
targeted exploration, and failure-focused diagnostics. Routine work does not
create new worktrees, evidence archives, or Planner rounds without a concrete
reason.

The adaptive development workflow remains:

```text
idea → scope → audit → architect → design → develop → check/verify
     → test → check/review → document → sync
```

## Local validation

Maintainers can run `bash scripts/validate_repository.sh --self-test` for the
repository's structural, contract, link, frontmatter, and negative-fixture
checks. It is local-only and does not add CI, a runtime, or a deployment check.
