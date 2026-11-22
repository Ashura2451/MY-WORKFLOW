# Decision: ORCHESTRA is Markdown-first and human-mediated

- **Status:** Ratified by architectural correction
- **Objective:** Make ORCHESTRA accurately support the Business Owner's actual
  Planner → packet → Executor → packet workflow.
- **Context:** The previous upgrade added a Python control plane, CLI,
  generated-context bundler, reference Executor, acceptance engine, and proof
  harness. Those components tested an imagined runtime rather than the two
  independent AI environments used by the Business Owner.

## Decision

ORCHESTRA has no executable orchestration system. Markdown is the operating
framework and Agent Skills are progressive-disclosure instruction packages.
The Business Owner manually transfers copyable packets between a web Planner
and a repository-capable IDE Executor. The Planner owns architecture,
sequencing, and final technical audit; the Executor owns repository inspection,
implementation, testing, and evidence reporting; the Business Owner owns final
business authority.

## Consequences

- Remove `aios_control`, its CLI, typed runtime contracts, routing/policy/audit
  engines, reference adapter, acceptance engine, simulations, proof tests,
  packaging, and generated-context synchronizer.
- Keep the useful governance as concise Markdown in role instructions,
  contracts, governance files, and selected skills.
- Install Executor guidance by a reviewed copy/update procedure into one local
  `.orchestra/` directory. Preserve modified files and never silently merge.
- Keep `.aios/vision.md`, `.aios/architecture.md`, and `.aios/repo_truth.md` as
  consumer-owned canonical truth.
- Keep compatibility pointers thin and provider-neutral; they point to local
  canonical Markdown instead of duplicating it.
- Evaluate the documented workflow structurally and, when available, with a
  real Planner/Executor smoke test. Never present simulations as live proof.

## Retained intelligence

The Markdown framework retains authority boundaries, evidence provenance,
criterion-level acceptance, design research and visual review, security and
impact analysis, data integrity, release safety, domain research,
performance-measurement validity, documentation, learning, and source-control
checkpoint guidance. These are activated proportionally by the Executor and
audited by the Planner rather than routed by code.

## Supersession note — 2026-11-22

The historical decision above remains an accurate record of the architecture
ratified on 2026-10-26. The active handoff vocabulary and authority model were
later refined by the Outcome Brief redesign: see
[SYSTEM_CHANGELOG.md](../SYSTEM_CHANGELOG.md) and
[HANDOFF.md](../HANDOFF.md). The current model keeps the Markdown-first,
human-mediated boundary but gives the Executor ordinary autonomy and makes
Planner product-fitness review optional and proportional.
