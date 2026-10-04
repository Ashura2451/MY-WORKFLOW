# ORCHESTRA Architecture

> Canonical truth artifact: intended system architecture.

ORCHESTRA is an executor-agnostic operating system for AI-assisted software engineering. Its architecture preserves authority boundaries, converts objectives into explicit work contracts, routes work through risk-aware capabilities, records implementation evidence, audits results, and synchronizes truth when authorized.

## Conceptual Flow

```text
BUSINESS OWNER
  -> PLANNER / ARCHITECT / EXPERT
  -> ORCHESTRA
  -> CAPABILITY SELECTION
  -> EXECUTION PACKET
  -> EXECUTOR ADAPTER / REPOSITORY-CAPABLE AGENT
  -> REPOSITORY
  -> RESULT PACKET
  -> PLANNER / AUDITOR
  -> PASS / REMEDIATE / ESCALATE
  -> CONVERGENCE
```

The Planner is provider-neutral and may be any capable reasoning model. The
Executor is provider-neutral and may be any compatible repository-capable agent.
ORCHESTRA is the shared operating system for truth, governance, workflow,
skills, contracts, risk/autonomy, validation, handoff, and convergence; it is
not itself the Planner or an autonomous planning agent.

## Capability Architecture Reset

The control plane treats a capability as a canonical definition with stable
identity, metadata, actor projections, delivery status, and verification rules.
A capability is not a provider-discovered skill alone; it is a provider-neutral
unit rendered for Planner and Executor audiences from one definition. The
canonical registry is `aios_control.capabilities.CANONICAL_CAPABILITIES`;
Agent Skills are optional detailed instruction packages, not additional
capability authorities. Runtime selection and inline instructions come from
the registry.

The canonical source lives in `aios_control.capabilities.CANONICAL_CAPABILITIES`.
The Planner and Executor receive actor-specific projections through the same
metadata. Definitions are AVAILABLE only when executable. Per-packet delivery
records capture selection rationale, actor, inline method, actionable
instruction, and status. Status advances AVAILABLE -> DELIVERED when the packet
crosses the adapter boundary and to ACKNOWLEDGED only when the adapter confirms
receipt; missing acknowledgements cancel and escalate. The registry definition
is never mutated to represent a task's delivery state.

## Packet Boundary

The control plane distinguishes machine protocol objects from human transport
objects. `ExecutionPacket` carries the Planner-to-Executor payload and is the
actual input to the executor adapter; it includes the selected canonical
capabilities and their Executor projections. The internal `TaskContract` remains
the control plane's governed planning record. `ResultContract` is the typed
executor result consumed by audit, while `ResultPacket` is its human-facing
return projection. `EvidencePacket` bounds facts and records inspected paths,
commands, and unknowns for a focused repository response. The user copies one
packet at each boundary; there is no parallel Session or Execution Brief
workflow.

## Canonical Truth Model

There are exactly three canonical truth artifacts:

- `.aios/vision.md`: business intent.
- `.aios/architecture.md`: intended architecture.
- `.aios/repo_truth.md`: observed repository reality.

Other files may hold state, governance, contracts, evidence, prompts, decisions, or adapter instructions. They must not redefine canonical truth.

### Private Capability Distribution

ORCHESTRA's proprietary Agent Skills remain in the private installation and are
packaged as standard `SKILL.md` directories with optional supporting resources.
`orchestra init` creates only project-owned `.aios` context; it does not copy
the capability library into consumer repositories. `orchestra skills-path`
provides an optional installed path for agent clients that support user-level or
global skill discovery. Required capability delivery does not depend on that
discovery: selected Executor instructions are included inline in the
ExecutionPacket and acknowledged by the adapter. Provider-native discovery is
only a convenience for additional progressive-disclosure material. Any
capability exposed to an Executor may be inspected by that Executor; the source
is not automatically committed, archived, or deployed with the consumer
project.

### Personal Machine Installation

For the personal-use operating model, ORCHESTRA is installed once in a
dedicated machine-local environment at `~/.orchestra/venv`. A stable user-level
executable path such as `~/.local/bin/orchestra` points to that installation,
so projects do not need ORCHESTRA environments or shell activation. The wheel
remains the reproducible installation, upgrade, rollback, and recovery artifact;
it is not a consumer-project dependency. Project-owned truth remains inside
each project's `.aios/` directory.

Optional project context files such as `AGENTS.md`, build plans, progress trackers, library notes, UI tokens, UI rules, UI registries, and executor-specific pointers may guide execution. They are context, work state, evidence, or adapter metadata, not canonical truth.

### Repository Truth Synchronization Semantics

The observed repository reality is recorded in `.aios/repo_truth.md`. It tracks the structural layout signature and the baseline observation commit. It uses a portable repository identifier (e.g., `ORCHESTRA`) rather than a machine-specific absolute path to remain valid across environments.

Truth freshness incorporates both committed changes and uncommitted working-tree state:

- **Fresh**: The structural layout matches, the working tree has no uncommitted changes affecting repository truth, and any committed changes since the baseline observation are authorized synchronization artifacts (`.aios/repo_truth.md`, `SYSTEM_CHANGELOG.md`, `.aios/evidence/`, and `.aios/state/`).
- **Slightly Stale**: The layout matches, but reality-bearing files have been modified since the baseline commit, or tracked synchronization/reality files are modified or staged in the working tree. An uncommitted synchronization-only edit is still not `Fresh`; it becomes `Fresh` only after an authorized synchronization commit.
- **Stale**: The structural layout no longer matches (e.g., untracked repository files or deleted files).

A completed checkpoint is perfectly `Fresh` because updating the truth and evidence files does not alter the underlying semantic reality of the codebase. A "one-commit lag" is therefore not an error state, but the exact mechanism proving that only synchronization artifacts changed since the observation.

## Information Classes

- Truth: authoritative business, architecture, and repository reality facts.
- Work State: current objective, scope, stage, pending decisions, and handoff state.
- Evidence: validation results, diffs, reviews, audit findings, and result reports.
- Governance: authority, risk, autonomy, protected operations, approval gates, and escalation rules.

## Authority Boundaries

- Business Owner owns vision, priorities, product direction, commercial decisions, and business tradeoffs.
- Planner / Architect / Expert / Auditor owns problem analysis, domain discovery, architecture, technical strategy, technical tradeoffs, system boundaries, sequencing, technical risk, Task Contract creation, and technical audit.
- Executor / Coding Agent owns repository inspection, implementation, commands, tests, validation, cleanup, and implementation reporting.
- The Planner performs proportional domain discovery when the Business Owner is unfamiliar with a specialized, regulated, operationally complex, or high-consequence domain. It distinguishes facts, inferences, assumptions, business decisions, technical decisions, and open questions, and flags matters requiring qualified human review.
- The Business Owner owns vision, priorities, product direction, commercial decisions, business tradeoffs, and final approval; objectively determinable technical choices remain with the Planner.

Executor output informs architecture but does not silently become architecture.

## Core Domains

### Governance

Defines authority boundaries, approval gates, risk model, autonomy model, protected operations, and escalation conditions.

### AIOS Brain

Interprets truth artifacts, evaluates convergence, selects workflow routes, and keeps decision quality grounded in evidence. It supports the Planner; it does not replace the Planner's domain discovery, product reasoning, or technical authority.

### Control Plane

Turns objectives into Task Contracts, selects required capabilities, determines autonomy, and coordinates execution, audit, remediation, and synchronization.

The executable control plane is the `aios_control` package. It is an operational mechanism, not a canonical truth artifact and not a fourth authority. Proof coverage lives in `tests/test_proof_harness.py`. Operator commands are documented in `.aios/governance/control_loop.md`.

### Contracts

Defines the internal Task Contract, Result Contract, and Architectural Decision
Contract. These typed contracts remain the control plane protocol and are not
the user's copy/paste transport format. The control plane renders an
ExecutionPacket from the Task Contract, sends that packet to the adapter, and
renders a ResultPacket from the Result Contract for return to the Planner.
Optional scope, build plan, workflow depth, delivery strategy, and project
context artifacts do not replace either the contract or packet boundary.

### Engineering Capability Layer

Provides reusable workflow capabilities from the single runtime registry in
`aios_control.capabilities`. Policy routing resolves selected names against
that registry. Planner and Executor instructions are projections from the same
metadata. Agent Skills package selected capability guidance for compatible
clients; `.aios/capabilities/catalog.md` is descriptive documentation, not a
second routing registry.

### Executor Adapters

Accept an ExecutionPacket and return a ResultContract. Adapters remain thin and
must not duplicate governance, capability definitions, workflow logic, or
canonical truth. Provider-specific translation is confined to the adapter.

The generic adapter operations are `start`, `status`, `result`, and `cancel`.
`start` receives an ExecutionPacket and returns an ExecutionHandle whose
acknowledged capability names form the delivery receipt. Core AIOS must not
branch on vendor identity. A reference adapter exists for deterministic proof;
vendor adapters are optional and isolated. Public types are exported from the
package root and defined once in `aios_control.capabilities`.

Agent Skills are a supported packaging format for capabilities when reuse or portability justifies them. A skill's `SKILL.md`, scripts, references, assets, and adapter metadata are packaging and instructions, not AIOS protocol.

### Evidence and Audit

Collects validation results, implementation reports, drift findings, and review outcomes. Evidence supports audit decisions: pass, remediate, replan, block, or escalate.

## Control Loop

1. Receive objective.
2. Establish truth.
3. Classify work.
4. Assess risk.
5. Determine autonomy.
6. Select required capabilities.
7. Create the internal Task Contract and render the Execution Packet.
8. Send the Execution Packet to the executor adapter.
9. Collect the Result Contract and render the Result Packet.
10. Audit.
11. Complete, remediate, replan, block, or escalate.
12. Synchronize truth.
13. Select next objective.

The loop is executable. Audit outcomes are PASS, REMEDIATE, or ESCALATE. Default remediation budget is three attempts.

## Current-to-Target Migration Decisions

| Existing concept                | Decision              | Target role                                                                             |
| ------------------------------- | --------------------- | --------------------------------------------------------------------------------------- |
| Task Contract                   | KEEP                  | Internal typed planning and governance protocol.                                        |
| Result Contract                 | KEEP                  | Internal typed execution result consumed by audit.                                      |
| Execution Brief                 | DELETE                | No separate human artifact; its useful content is rendered in the Execution Packet.     |
| ORCHESTRA Session               | DELETE                | No accumulated session package or session state.                                        |
| HANDOFF.md                      | CONSOLIDATE           | Document the single packet boundary and bounded evidence exchange.                      |
| Evidence Request                | KEEP                  | Focused bounded request for repository facts.                                           |
| Evidence Response               | RENDER FROM NEW MODEL | Use EvidencePacket with paths, commands, facts, and unknowns.                           |
| `skills/`                       | KEEP                  | Optional detailed instruction packages; not a routing registry.                         |
| Policy and routing              | CONSOLIDATE           | Typed work kind and risk policy select canonical registry names; no keyword classifier. |
| Provider/resource discovery     | KEEP                  | Optional optimization only; inline packet instructions deliver required capabilities.   |
| CLI surfaces                    | RENDER FROM NEW MODEL | Point users to Execution Packet and Result Packet; skill discovery remains optional.    |
| Planner documentation           | RENDER FROM NEW MODEL | Explain packet creation, evidence limits, and audit of Result Packet.                   |
| Executor documentation          | RENDER FROM NEW MODEL | Explain packet consumption, explicit delivery receipt, execution, and result reporting. |
| Package resources and templates | RENDER FROM NEW MODEL | Ship packet-oriented docs and architecture seed; no Brief or Session template.          |

The registry owns capability identity, purpose, applicability, actor metadata,
delivery method, availability, and inline actor projections. Skills may add
detail but cannot override these fields or introduce routing aliases. No
compatibility wrapper modules are retained because the redundant modules were
introduced during this reset and have no prior consumers to preserve.

## Risk Model

Risk is categorized from impact, blast radius, uncertainty, and irreversibility.

- Low: documentation, isolated tests, formatting, safe cleanup.
- Medium: UI changes, API changes, dependency changes, moderate refactors.
- High: authentication, authorization, tenant isolation, schema changes, migrations, financial logic, infrastructure.
- Critical: destructive production operations, irreversible data operations, security boundary changes, major business policy changes.

Categorical classification is preferred unless repository policy requires scoring. The executable classifier is `aios_control.policy.assess_risk`.

## Autonomy Model

- A0 Manual: human approval required before action.
- A1 Assisted: executor proposes; human or architect approves meaningful steps.
- A2 Closed Loop: executor may inspect, implement, validate, and report within a bounded scope.
- A3 Conditional Autonomy: executor may proceed through bounded remediation when risk, scope, and escalation conditions are explicit.

Autonomy is risk-aware. Critical work requires explicit approval gates.

## Bounded Remediation

Default remediation budget is three attempts:

```text
Execute -> Validate -> Diagnose -> Remediate -> Validate
```

When the retry budget is exhausted, the workflow blocks or escalates. Uncontrolled autonomous retry loops are prohibited.

## Adaptive Workflow

Low-risk work may use a minimal route. Normal work may use scope, audit, architect, develop, verify, test, and sync. High-risk work adds stronger gates and independent review. Independent review is required only when risk or blast radius justifies it.

Workflow depth may be recorded as Prototype, Alpha, Beta, or GA to suggest the post-development verification tail. Delivery strategy may be recorded as Tracer Bullet, Skateboard, Facade, or Journey to shape task order. Both are routing aids subordinate to risk, autonomy, and authority policy.

Implementation must pass an input coverage gate before building: every value the work must produce, compute, persist, or display needs a named source in the Task Contract, project context, or architectural decision. If the source is missing and the choice is load bearing, the workflow routes to architecture or records an explicit Assumed decision when authorized.

Runtime verification is distinct from static checks and tests. Static checks verify structure, runtime verification proves the real system behavior against acceptance criteria, and tests preserve selected behavior over time.

Consent-based discovery is required before searching for external tools, Agent Skills, MCP servers, or current web facts unless the user explicitly requested the search. Discovery results are evidence and may inform contracts or decisions.

Skill and instruction size matter. Capability instructions should stay lean, use progressive disclosure, and move rare long guidance into references loaded only when needed.

## Portability

ORCHESTRA may learn from JS Mastery workflow patterns such as scope, audit, architect, develop, check, test, debug, document, and sync, but the architecture remains AIOS-native. No executor adapter may own governance, contracts, risk policy, autonomy policy, or truth.

The upstream inspection evidence and capability matrix live in `.aios/evidence/upstream_jsm_inspection.md`.
