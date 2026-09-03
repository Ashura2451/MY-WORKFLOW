# SYSTEM_CHANGELOG

> Operational evidence. This file is not canonical truth.

Canonical truth remains `.aios/vision.md`, `.aios/architecture.md`, and `.aios/repo_truth.md`.

## 2026-09-03 — Truth-sync and validation evidence hardening

- Synchronization now escalates when requested, applied, and verified evidence does not establish `truth_synchronized`; the stage cannot report success unconditionally.
- Validation evidence now requires explicit trusted provenance, preventing `observed=true` from an Executor alone from being treated as control-plane observation.

## 2026-09-03 — Machine-local personal installation

- Documented one dedicated `~/.orchestra/venv` installation with stable `~/.local/bin` CLI symlinks, so daily use works across projects and fresh terminals without environment activation.
- Added explicit upgrade, rollback, corruption recovery, and restart guidance while preserving wheel packaging and consumer-project isolation.

## 2026-09-03 — Installed onboarding documentation

- Packaged `ORCHESTRA-GUIDE.md`, `PLANNER.md`, `EXECUTOR.md`, and `HANDOFF.md` as installed framework documentation and exposed them through `orchestra docs-path`.
- Updated the first-use path so users verify the CLI, open the installed guide, and only then initialize a consumer project.
- Documented the current private artifact acquisition limitation without inventing a public registry or automatic download channel.

## 2026-09-03 — Planner truth-sync boundary

- Clarified that the Planner identifies canonical-truth changes and emits Truth Sync Instructions, while the Executor applies, validates, and reports repository-file mutations.
- Added the Truth Sync Instruction to the existing handoff/session transport without creating a fourth truth file, schema, or synchronization subsystem.

## 2026-09-03 — First-use installation clarity

- Documented the supported private wheel/artifact installation path, explicit CLI verification, environment/path recovery guidance, independent project initialization, and multi-project use.
- Added `orchestra --version` and clarified normal consumer commands versus maintainer diagnostics without adding an installer or package manager.

## 2026-09-03 — Planner, Executor, and Session refinement

- Consolidated the full Planner operating model into `PLANNER.md`, added the repository-capable Executor operating guidance in `EXECUTOR.md`, and added `HANDOFF.md` for the ephemeral ORCHESTRA Session transport format.
- Simplified `ORCHESTRA-GUIDE.md` to three novice actions with copyable Planner Starter, Executor Handoff, Planner Audit Return, Evidence Request, and Evidence Response blocks.
- Preserved the private framework boundary: `orchestra init` creates project-owned `.aios` context only, while `orchestra skills-path` exposes the ORCHESTRA-controlled capability location for compatible clients.

## 2026-09-03 — ORCHESTRA product identity

- Renamed the current public product identity, distribution, and primary CLI to ORCHESTRA, described as the operating system for AI-assisted software engineering.
- Renamed the human onboarding guide to `ORCHESTRA-GUIDE.md` and retained `my-workflow` as a direct console-script compatibility alias for the same implementation.
- Updated current canonical identity references and prompts without changing the internal `aios_control` import package or AIOS architecture.

## 2026-09-03 — Planner and Executor user workflow

- Added a novice-facing guide that explains the provider-neutral Planner to Coding Agent workflow, copyable Execution Brief and Result packages, and focused Evidence Request and Evidence Response exchanges.
- Clarified README and planner prompt onboarding so repository access, project-context inputs, domain research, audit inputs, and the existing Task and Result Contracts are explicit.
- Expanded the handoff skill to cover Planner, Executor, owner, reviewer, evidence, and escalation transitions without adding a new protocol or state system.

## 2026-09-02 — Elite quality pass

- Hardened omitted governance inputs, explicit architecture authorization, control-loop rationale, repository truth metadata, skill validation, portable skill language, CLI onboarding, and workflow scenarios.

## 2026-09-02 — MY-WORKFLOW release

- Packaged the reusable AIOS control plane as `my-workflow`, with `my-workflow init` installing the real workflow and design skill bundle into an independent consumer repository.
- Removed conversation checkpoint artifacts while retaining canonical truth, governance contracts, and permanent engineering records.
- Verified source tests, AIOS validation, packaged installation, consumer initialization, and remote publication readiness.

## 2026-09-02 — Final AIOS engineering and design workflow integration

- What changed: Completed the final repository pass by adding the missing design capability package under `skills/design/`, making `python3 -m aios_control init` install the design skill alongside the engineering bundle, and making the real workflow contract explicit for UI work through `DESIGN.md`. The repository now carries the AIOS governance layer, the real JSM-style engineering skills, a design workflow, and executor-neutral routing without elevating upstream packages into competing authority.
- Architectural significance: MY-WORKFLOW remains a governance + control system with a portable engineering capability layer and real design support, not a fork of JSMastery. AIOS truth remains authoritative; design guidance and workflow skills are subordinate operational capability layers.
- Validation result: `python3 -m unittest discover -v`, `bash scripts/validate_aios_v2.sh`, and `git diff --check` all pass. A fresh consumer bootstrap proof confirms real installation of the workflow bundle, including the design skill.
- Remote publication: final integration is ready for canonical publication once the working tree is committed and pushed.
- Decisions: The completed workflow supports `idea → scope → audit → architect → design → develop → check verify → test → check review → document → sync`, with `debug` available whenever defects appear. UI work is gated by `DESIGN.md` or a research-driven design direction before material implementation.
- Notable risks: None. The system remains adaptive and only invokes design ceremony for material UI work.

## 2026-09-02 — Init Command (my-workflow init)

- What changed: Added a minimal initialization command `python3 -m aios_control init` which scaffolds a minimal `.aios/` governance structure (`vision.md`, `architecture.md`, `repo_truth.md`, `decisions/`, `evidence/`). It seeds `repo_truth.md` using the repository observation model when possible.
- Architectural significance: Low — scaffolding only. Does not create canonical truth or make architectural decisions.
- Validation result: Tests added for initialization behavior; proof run against a temporary consumer repository.
- Remote publication: commit added to `aios/main`.
- Decisions: No AIOS architectural decisions made by init.
