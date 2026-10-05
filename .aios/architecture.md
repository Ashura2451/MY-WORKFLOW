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

The Planner is a chat-based, provider-neutral reasoning role and has no direct
consumer-repository access. It does not use repository connectors, shell, Git,
package, build, test, runtime, filesystem, IDE, or coding-agent tools to inspect
or operate on the repository, and never directly changes repository files or
`.aios` truth. This is invariant regardless of tools exposed by a chat platform.
The Planner reasons from supplied truth, explicitly supplied repository
evidence, and external non-repository research only. The human transports
Evidence Requests to the Executor and returns EvidencePackets. The central
ORCHESTRA runtime provides CLI/control-loop functionality; initialized projects
receive a generated snapshot of reusable working context.

## Capability Architecture Reset

The central registry `aios_control.capabilities.CANONICAL_CAPABILITIES` owns
capability identity, applicability, risk metadata, and the canonical paths to
full local material. All source `skills/` and supporting files are packaged in
the wheel and copied byte-for-byte into each project's `.orchestra/skills/`.
The registry does not repeat full skill behavior. Capability paths are checked
against the generated source snapshot and selected by name in the Execution
Packet. Provider-native/global discovery is not required.
Generic skills must remain executable from the project-local `.orchestra`
context without assuming a specific provider, IDE, model family, or agent mode.
Provider-specific material is allowed only as an explicit projection or adapter
metadata derived from the same generic capability source.

## Packet Boundary

The control plane distinguishes machine protocol objects from human transport
objects. `ExecutionPacket` carries task-specific scope, evidence, acceptance
criteria, and required capability identifiers; it does not duplicate full skill
contents. The Executor resolves those names against `.orchestra/skills/` and
supporting local files. The internal `TaskContract` remains a central runtime
governance record. `ResultContract` is the typed result consumed by audit;
`ResultPacket` is its human-facing transport projection and preserves the
audit-critical fields needed because the Planner has no direct repository
access.
`EvidencePacket` carries bounded facts, paths, commands, and unknowns. The
normal human bridge is one Execution Packet and one Result Packet.
The Execution Packet also carries explicit included/excluded paths and, when
applicable, task-bound approval evidence. The Result Packet preserves task
identity, scope assessment evidence, and validation provenance for audit.
Provenance is classified evidence, not cryptographic authentication. When
repository evidence is missing, the Planner sends an Evidence Request through
the human; the Executor inspects the requested scope and returns an
EvidencePacket; the human supplies it to the Planner.

## Canonical Truth Model

There are exactly three canonical truth artifacts:

- `.aios/vision.md`: business intent.
- `.aios/architecture.md`: intended architecture.
- `.aios/repo_truth.md`: observed repository reality.

Other files may hold state, governance, contracts, evidence, prompts, decisions, or adapter instructions. They must not redefine canonical truth.

### Runtime, Project Context, and Project Truth

- **ORCHESTRA runtime:** installed once per user on the machine. The Python
  package, CLI, control loop, adapters, tests, release tooling, and maintainer
  scripts remain central and are never copied into a consumer project.
- **ORCHESTRA project context:** `orchestra init` generates `.orchestra/` from
  canonical repository resources. It contains the complete skill tree and
  supporting material, Executor role guidance and entrypoint, protocols,
  and contract references. It is a versioned snapshot, not a separately
  installed package and not business or architecture truth.
- **Project truth:** `.aios/` contains exactly `.aios/vision.md`,
  `.aios/architecture.md`, `.aios/repo_truth.md`, `.aios/decisions/`, and
  `.aios/evidence/`. No `.orchestra/` artifact can override this authority.
  During initialization, missing vision and architecture files are materialized
  from central bootstrap templates as explicitly uninitialized `.aios/`
  placeholders; the templates are not copied into `.orchestra/`. The
  placeholders are not established project truth until their prompts are
  replaced with approved project-specific content. Existing truth files are
  preserved byte-for-byte.

The generated `.orchestra/manifest.json` records package version, context schema
version, deterministic source-content revision, capability-registry digest,
generation time, and hashes of managed files. `orchestra sync` updates
unchanged generated files, restores missing ones, removes unchanged obsolete
managed files, and reports rather than overwrites locally modified files. It
never changes `.aios/`. A provider-neutral root `AGENTS.md` entrypoint is created
when absent. If it already exists, init adds a marked ORCHESTRA section and sync
updates only that section, preserving user-authored bytes outside its explicit
markers. Unsafe files or malformed markers are reported with the exact recovery
section; the local `.orchestra/` context is still materialized.
Provider-specific context entrypoints are optional pointers to the generic
context. They must not become a second source of execution semantics.

`DESIGN.md` remains separate and describes the consumer product's design
direction. The local design skill explains how to perform the work; it does not
impose ORCHESTRA's own visual identity.

### Personal Machine Installation

For the personal-use operating model, ORCHESTRA is installed once in a
dedicated machine-local environment at `~/.orchestra/venv`. A stable user-level
executable path such as `~/.local/bin/orchestra` points to that installation,
so projects do not need ORCHESTRA environments or shell activation. The wheel
remains the reproducible installation, upgrade, rollback, and recovery artifact;
it is not a consumer-project dependency. Project-owned truth remains inside
each project's `.aios/` directory.

Optional project context files such as user-owned `AGENTS.md`, build plans,
progress trackers, library notes, UI tokens, and executor pointers remain
subordinate to `.aios/` truth. `orchestra sync` will not replace user-owned
context files.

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
- Planner / Architect / Expert / Auditor owns problem analysis, domain discovery, architecture, technical strategy, technical tradeoffs, system boundaries, sequencing, technical risk, Task Contract creation, and audit of supplied ResultPackets and evidence. The Planner has no direct consumer-repository access and does not inspect files, run commands, or mutate the repository.
- Executor / Coding Agent owns repository inspection, implementation, commands, tests, validation, cleanup, repository truth synchronization, and implementation reporting. It returns repository facts in EvidencePackets and results in ResultPackets.
- Git authorship belongs to the human/project owner by default. The Executor uses the repository's existing identity and does not add AI/tool attribution or push without explicit Business Owner authorization; see `.aios/governance/authority.md`.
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
renders a ResultPacket from the validated Result Contract for return to the
Planner. Completed results must carry substantive actual scope, validation
evidence, and AIOS handoff; implementation/documentation work must report
changed files unless task semantics explicitly allow no repository changes.
Optional scope, build plan, workflow depth, delivery strategy, and project
context artifacts do not replace either the contract or packet boundary.

### Engineering Capability Layer

The runtime registry in `aios_control.capabilities` owns names and metadata;
the full `skills/` source tree owns detailed reusable procedures. `.orchestra/`
is a generated snapshot of those canonical sources. Registry context paths are
validated against the generated files. Skills may provide detailed procedure,
examples, and supporting resources but cannot redefine capability identity or
routing.

### Executor Adapters

Accept an ExecutionPacket and return a ResultContract. The local Executor reads
the generated role/protocol/capability material directly from the project.
Adapters remain thin and provider-specific projections, when required, derive
from the same canonical role source. They must not duplicate capability
behavior, governance, or canonical truth.

The generic adapter operations are `start`, `status`, `result`, and `cancel`.
`start` receives an ExecutionPacket and returns an ExecutionHandle whose
acknowledged capability names form the receipt. Core AIOS must not branch on
vendor identity. A reference adapter exists for deterministic proof; vendor
adapters are optional and isolated. Public types are exported from the package
root and defined once in `aios_control.capabilities`.

Agent Skills are a supported packaging format for capabilities when reuse or portability justifies them. A skill's `SKILL.md`, scripts, references, assets, and adapter metadata are packaging and instructions, not AIOS protocol.

### Evidence and Audit

Collects validation results, implementation reports, drift findings, and review outcomes. Evidence supports audit decisions: pass, remediate, replan, block, or escalate.

## Control Loop

1. Receive objective and supplied project truth.
2. Assess supplied truth and transported repository evidence; request an
   EvidencePacket from the Executor when repository facts are missing.
3. Classify work.
4. Assess risk.
5. Determine autonomy.
6. Select required capabilities.
7. Assess architecture and technology fitness when relevant to the task or
   project evidence; do not presume replacement, then create the internal Task
   Contract and render the Execution Packet.
8. Send the Execution Packet to the executor adapter.
9. Collect the Result Contract and render the Result Packet.
10. Audit task identity, scope evidence, validation evidence, architecture,
    acceptance, and truth accuracy.
11. Complete, remediate, replan, block, or escalate.
12. The Planner specifies authorized truth updates in the Execution Packet;
    the Executor performs and validates repository changes and reports them in
    the ResultPacket.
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
| `skills/`                       | KEEP                  | Central canonical full procedures; generated byte-for-byte into `.orchestra/skills/`.   |
| Policy and routing              | CONSOLIDATE           | Typed work kind and risk policy select canonical registry names; no keyword classifier. |
| Provider/resource discovery     | CONSOLIDATE           | No required global discovery; local `.orchestra/` is the Executor source.               |
| CLI surfaces                    | RENDER FROM NEW MODEL | Point users to Execution Packet and Result Packet; skill discovery remains optional.    |
| Planner documentation           | RENDER FROM NEW MODEL | Explain packet creation, evidence limits, and audit of Result Packet.                   |
| Executor documentation          | RENDER FROM NEW MODEL | Materialize full role guidance and a provider-neutral local entrypoint.                 |
| Package resources and templates | RENDER FROM NEW MODEL | Central wheel ships canonical context sources; init generates the filtered project set. |

The registry owns capability identity, purpose, applicability, risk, and local
context paths. Skills provide complete procedures and supporting references.
The manifest validates the generated snapshot against canonical sources; no
consumer copy is independently maintained.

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

Low-risk work may use a minimal route. Normal work may use scope, audit, architect, develop, verify, test, and sync. High-risk work adds stronger gates and independent review. Independent review is required only when risk or blast radius justifies it. A typed material-UI objective routes through the canonical `design` capability before implementation; routing does not depend on keyword matching or a provider-specific executor.

Workflow depth may be recorded as Prototype, Alpha, Beta, or GA to suggest the post-development verification tail. Delivery strategy may be recorded as Tracer Bullet, Skateboard, Facade, or Journey to shape task order. Both are routing aids subordinate to risk, autonomy, and authority policy.

Implementation must pass an input coverage gate before building: every value the work must produce, compute, persist, or display needs a named source in the Task Contract, project context, or architectural decision. If the source is missing and the choice is load bearing, the workflow routes to architecture or records an explicit Assumed decision when authorized.

Runtime verification is distinct from static checks and tests. Static checks verify structure, runtime verification proves the real system behavior against acceptance criteria, and tests preserve selected behavior over time.

Consent-based discovery is required before searching for external tools, Agent Skills, MCP servers, or current web facts unless the user explicitly requested the search. Discovery results are evidence and may inform contracts or decisions.

Skill and instruction size matter. Capability instructions should stay lean, use progressive disclosure, and move rare long guidance into references loaded only when needed.

## Portability

ORCHESTRA may learn from JS Mastery workflow patterns such as scope, audit, architect, develop, check, test, debug, document, and sync, but the architecture remains AIOS-native. No executor adapter may own governance, contracts, risk policy, autonomy policy, or truth.

The upstream inspection evidence and capability matrix live in `.aios/evidence/upstream_jsm_inspection.md`.
