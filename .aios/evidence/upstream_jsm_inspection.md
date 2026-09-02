# Upstream JS Mastery Inspection

> Evidence, not canonical truth.

Inspection date: 2026-09-02

## Sources Inspected

- `https://github.com/jsmastery-pro/skills`
- `https://github.com/jsmastery-pro/pilot`
- `https://github.com/jsmastery-pro/context-driven-dev`
- `https://agentskills.io/specification`

Temporary clones were inspected under `/private/tmp/jsm-skills`, `/private/tmp/jsm-pilot`, and `/private/tmp/jsm-context-driven-dev`.

## Repository Findings

### JSMastery Skills

- Repository structure includes `.claude/agents`, `.github/workflows`, `docs`, `scripts`, `skills`, `CLAUDE.md`, `README.md`, and `package.json`.
- Skills are implemented as Agent Skills under `skills/<name>/SKILL.md` with supporting `agents/openai.yaml`, mode files, internal references, prompts, templates, and guides.
- Capabilities include `scope`, `audit`, `architect`, `develop`, `check`, `test`, `debug`, `document`, and `sync`.
- Workflow state lives in repository files: scope, specs, `AGENTS.md`, review findings, tests, design docs, and documentation outputs.
- Main repository uses `docs/specs/` for decisions and build specs.
- `develop` may create an `Assumed` spec only when the engineer explicitly chooses to build before a load bearing decision is deliberated.
- `check` has two modes: runtime verification and fresh model review.
- `scripts/check-portability.mjs` validates skill portability, frontmatter, OpenAI adapter metadata, duplicated contract blocks, style constraints, and size budgets.
- `scripts/analyze-token-usage.mjs` analyzes Claude Code transcript token usage, including main thread versus subagent cost.

### JSMastery Pilot

- Pilot is an earlier or alternate skills repository with similar skills and scripts.
- It uses `docs/adr/` as the architectural decision location rather than the main skills repository's `docs/specs/`.
- It retains the same broad workflow loop, context files, review model, debug loop, and portability orientation.
- Useful difference: ADR naming makes the decision-record nature explicit, but it is less integrated with the build-spec contract than the newer specs model.

### JSMastery Context-Driven Development

- Repository contains a `context/` directory with nine templates:
  - `project-overview.md`
  - `architecture.md`
  - `build-plan.md`
  - `code-standards.md`
  - `library-docs.md`
  - `ui-tokens.md`
  - `ui-rules.md`
  - `ui-registry.md`
  - `progress-tracker.md`
- These files are project context, not universal truth. In AIOS terms they map to optional project context, executor-facing instructions, work state, and evidence.
- `architecture.md` overlaps with AIOS canonical architecture, so it must not be copied as a competing truth file.
- `progress-tracker.md` overlaps with AIOS work state and should map to `.aios/state/`.
- UI files are useful as optional domain context for frontend projects, not core AIOS truth.

### Agent Skills Specification

- A skill is a directory with required `SKILL.md`.
- `SKILL.md` uses YAML frontmatter with required `name` and `description`.
- Optional fields include `license`, `compatibility`, `metadata`, and experimental `allowed-tools`.
- Optional directories include `scripts/`, `references/`, and `assets/`.
- Progressive disclosure is recommended: metadata is loaded at startup, `SKILL.md` when activated, and resources only when needed.
- The specification recommends validating skills with `skills-ref validate`.

## Capability Matrix

| Capability / Pattern | JSM Source | Current MY-WORKFLOW | Adopt | Adapt | Reject | Reason |
|---|---|---:|---:|---:|---:|---|
| Agent Skills format | Agent Skills spec, JSM skills | Mentioned but not concrete | Yes | Yes | No | Add compatibility guidance without requiring every capability to become a skill immediately. |
| Progressive disclosure | Agent Skills spec, JSM conventions | Lightly mentioned | Yes | Yes | No | Keeps AIOS lean and prevents all instructions from loading every time. |
| File carried workflow state | JSM README and workflow guide | Present as `.aios/state/` | Yes | Yes | No | Aligns with AIOS work state without copying `docs/scope/` as canonical. |
| Nested `AGENTS.md` context | JSM audit | Missing as explicit optional context | Yes | Yes | No | Useful executor-facing context. It must remain non-canonical beneath AIOS truth. |
| Thin `CLAUDE.md` pointer | JSM audit | Not represented | No | Yes | No | Good anti-duplication pattern for executor adapters, but optional and executor-specific. |
| Scope files | JSM scope | Task Contract plus state | No | Yes | No | Scope belongs in AIOS work state or Task Contract, not a competing planning authority. |
| Workflow tiers | JSM scope | Risk/autonomy model only | No | Yes | No | Adapt as workflow depth, subordinate to AIOS risk and autonomy. |
| Delivery strategies | JSM scope | Missing | No | Yes | No | Useful planning metadata for Task Contracts, not canonical architecture. |
| Specs as build contracts | JSM architect | Task Contract and decision contract | Yes | Yes | No | AIOS already has contracts; add explicit build-spec/decision relationship. |
| ADRs | JSM pilot | Architectural Decision Contract | No | Yes | No | Use AIOS decision contract rather than duplicate ADR format. |
| Assumed decisions | JSM skills and pilot | Present | Yes | Yes | No | Keep, but under Architect + Auditor authority and explicit executor limits. |
| Acceptance criteria thread | JSM workflow guide | Present in Task Contract | Yes | Yes | No | Strengthen traceability from Task Contract to validation evidence. |
| Develop decision gate | JSM develop | Partially present | Yes | Yes | No | Add explicit input coverage gate before implementation. |
| Runtime verify mode | JSM check | Generic check/test | Yes | Yes | No | Distinguish runtime verification from static checks. |
| Fresh model review | JSM check | Independent review concept | Yes | Yes | No | Keep for high-risk or GA-depth work, not mandatory. |
| Debug root-cause loop | JSM debug | Bounded remediation | Yes | Yes | No | Add reproduce, localize, hypothesize, verify loop as capability detail. |
| Test preferences | JSM test | Missing | No | Yes | No | Useful optional project state for code repositories, not needed in workflow-only repo. |
| Documentation generation | JSM document | Result Contract handoff | Yes | Yes | No | Keep as evidence/output capability. |
| Sync surgical ownership | JSM sync | Present conceptually | Yes | Yes | No | Strengthen rule that sync edits only owned lines/files. |
| Tool/skill/MCP discovery | JSM audit/sync/architect | Missing | No | Yes | No | Add consent-based capability discovery, optional and evidence-bound. |
| Token usage analyzer | JSM scripts | Missing | No | Defer | No | Valuable for large skill suites; defer until MY-WORKFLOW has real skills. |
| Portability validator | JSM scripts | Minimal validator | Yes | Yes | No | Extend local validator to check upstream evidence file and Agent Skills compatibility guidance. |
| UI tokens/rules/registry | context-driven-dev | Missing | No | Defer | No | Useful optional frontend context, not core AIOS. |
| Library docs context | context-driven-dev | Missing | No | Defer | No | Useful optional project context, especially for unstable APIs. |
| Progress tracker | context-driven-dev | `.aios/state/current_work.md` | No | Yes | No | Already represented as AIOS work state. |
| JSM-specific file layout | JSM repos | Different AIOS layout | No | No | Yes | Would make MY-WORKFLOW a JSM fork and create competing truth surfaces. |
| Claude-specific agent files | JSM repos | Thin executor adapters | No | Yes | No | Support as adapter metadata only, never architecture. |

## Reconciliation

Important missed items:

- Explicit upstream inspection evidence and capability matrix.
- Agent Skills compatibility requirements.
- Optional project context model for `AGENTS.md`, UI context, library docs, and progress state.
- Workflow depth and delivery strategy as AIOS routing metadata.
- Input coverage gate before implementation.
- Runtime verification as distinct from tests and static checks.
- Consent-based tool, skill, MCP, and web discovery.
- Token and instruction budget discipline for future skills.

Unnecessarily implemented:

- No major v2 file is unnecessary, but the first implementation underdocumented why capability catalog entries were adopted.

Duplicated concepts:

- Root compatibility prompts overlap with `.aios` support docs. They remain compatibility entrypoints and must not become authoritative.
- Context-driven-dev `architecture.md` would duplicate `.aios/architecture.md` if copied. It is rejected as canonical truth.

Incorrect authority boundaries:

- No current v2 authority boundary is fundamentally wrong. The correction strengthens that optional `AGENTS.md` and executor-specific files are context or adapters, not truth.

Missing contracts or governance:

- Add optional project context guidance and skill compatibility rules.
- Add workflow depth guidance as a routing aid subordinate to risk/autonomy.

Architecture impact:

- The architecture is refined, not replaced.
- MY-WORKFLOW remains executor-agnostic, governance-driven, business-aware, convergence-oriented, and independently maintainable.

