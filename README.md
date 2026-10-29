# ORCHESTRA

ORCHESTRA is a vendor-neutral, Markdown-first operating framework for a
human-mediated workflow between two independent AI environments:

```text
Business Owner → Planner environment → Execution Packet → Executor environment
       ↑                                      ↓
       └──────────── Result Packet ──────────┘
```

It is not an orchestration service, agent runtime, scheduler, CLI, or shared
memory system. No Python package, database, background process, or framework
dependency is required for normal use.

## The two environments

The Planner receives [PLANNER.md](PLANNER.md) manually in any suitable
conversational model or host. It reasons from business intent, project truth,
and evidence supplied by the Business Owner. For every task it performs a
proportionate research pass from supplied truth and transported evidence, uses
the findings to select and justify the next objective, creates a copyable
Execution Packet, and audits the returned Result Packet. It does not inspect
the consumer repository or run coding-agent tools.

The Executor is any model and host environment with the repository access and
tools required by the packet. It independently researches the relevant
repository and decision context before choosing an approach; Planner research
does not replace this pass. It reads the consumer project's instructions,
`EXECUTOR.md`, the relevant handoff contract, and only the skills selected by
task evidence. It inspects, implements, tests, verifies actual outcomes, and
returns a Result Packet when those capabilities exist; otherwise it reports
the limitation or works from manually supplied evidence. It does not
automatically communicate with the Planner.

The Business Owner manually transfers packets between environments and keeps
final authority over product intent, consequential choices, and approval.

## Start a project

1. In the consumer repository, follow [INSTALL.md](INSTALL.md) once. That
   procedure installs the selected Executor entrypoint, skills, `.orchestra/`
   context, and the comprehensive AI-specific local-only `.gitignore` policy,
   and creates `.aios/` from the canonical [templates/](templates/) when it is
   absent. Existing `.aios/` files are preserved and only missing required
   templates are added.
2. Give [PLANNER.md](PLANNER.md) to a conversational AI and provide the
   consumer's approved `.aios/` truth when relevant. Newly installed templates
   remain explicitly uninitialized; they are scaffolding, not evidence of
   project intent, architecture, or repository facts.
3. Ask the Planner for an Execution Packet.
4. Copy the packet into the selected Executor environment.
5. Copy the complete Result Packet back to the Planner for acceptance or the
   next objective.

## Framework source layout

- [PLANNER.md](PLANNER.md): self-sufficient Planner, Architect, Expert, and
  Auditor instructions for a conversational reasoning environment.
- [EXECUTOR.md](EXECUTOR.md): provider-neutral Executor operating
  instructions.
- [HANDOFF.md](HANDOFF.md): copy-and-paste Execution Packet and Result Packet
  format.
- [contracts/](contracts/): human-readable packet, acceptance, and decision
  contracts.
- [governance/](governance/): authority, risk, project-context, workflow, and
  evaluation guidance.
- [skills/](skills/): progressive-disclosure Agent Skills. The Executor
  selects them through reasoning and repository evidence; there is no code
  router.
- [templates/](templates/): generic `.aios/` truth scaffolding only.
- [compatibility/](compatibility/): optional native-entrypoint projections
  that keep always-loaded instructions small. The universal fallback is
  manual Markdown delivery; native skill directories are conveniences, not
  the definition of supported environments.

The framework repository retains its distributable skills, templates,
compatibility files, and installation sources; the consumer-only ignore policy
is applied to consumer repositories, not to those source assets. The
consumer's `.aios/`, `.orchestra/`, and known AI-provider instruction,
configuration, prompt, steering, and skill locations are local-only under
[INSTALL.md](INSTALL.md). They are intentionally not distributed by cloning
the application repository. Existing tracked paths require explicit owner
remediation because `.gitignore` does not untrack them. Installed ORCHESTRA
files are working instructions, never a replacement for project truth.

## Proportional governance

Every task requires research, but not every task needs every skill. The
Executor selects focused guidance when the objective involves material UI,
security or privacy, shared components, data integrity, API/event/third-party
integration contracts, reliability or recovery, AI-powered product behavior,
release operations, specialized domains, or performance. Design tasks require independent design research and visual
verification. Consequential tasks require criterion-level evidence with clear
distinctions between observed, reported, simulated, blocked, and unverified
results. A material UI task requires design research even when `DESIGN.md`
already exists, and frontend/backend acceptance is based on affected
experiences and operations rather than test counts or status codes. Small
corrections remain small and use a focused research pass.

See [ORCHESTRA-GUIDE.md](ORCHESTRA-GUIDE.md) for reusable packet examples and
[SYSTEM_CHANGELOG.md](SYSTEM_CHANGELOG.md) for project history.

## Local validation

Maintainers can run `bash scripts/validate_repository.sh --self-test` for the
repository's structural, contract, link, frontmatter, and negative-fixture
checks. It runs existing shell tests and `git diff --check`; it is local-only
and does not add CI, a runtime, or a deployment check.
