# ORCHESTRA Handoff

This is the human transport boundary between Planner and Executor. It is not
canonical project truth and it is not a second orchestration model.

The workflow is intentionally simple:

Planner -> Execution Packet -> Executor -> Result Packet -> Planner / Auditor

The contracts are human-readable Markdown schemas. The human boundary is the
packet: no Python preprocessing, shared memory, or postprocessing is needed.
The packet preserves the fields the Planner needs to audit without direct
repository access. Repository access belongs to the Executor. The human
transports project truth, Evidence Requests, EvidencePackets, and ResultPackets
between the roles.

## Execution Packet

Copy one Execution Packet from the Planner to the Executor. It normally covers
one complete coherent objective: investigation, implementation, validation,
in-scope remediation, documentation/changelog updates, affected local truth,
required `.orchestra/` synchronization, final review, and acceptance evidence.
It includes the approved objective, scope, selected capabilities, constraints,
acceptance criteria, validation requirements, and any truth-sync instructions.
Each packet carries the Planner's decision-relevant research and the Executor's
independent research obligations; the Result Packet records what was
investigated and how findings affected decisions.

```text
Execution Packet
Task ID:
Parent objective:
Split reason / completed / remaining / settled decisions (when applicable):
Objective:
Approved scope:
Approved paths:
Excluded paths:
Selected capabilities:
Why each capability is needed:
Capability path status (KNOWN / EXPECTED / UNRESOLVED; Executor resolves actual source):
Capability resolution requirements (selected / resolved path or MISSING / applied evidence):
Architectural decision state:
Architecture authorization:
Decision rationale:
Planner research (findings, sources/provenance, limitations, unresolved questions):
Executor independent research (specific repository, technical, domain, and
design questions; alternatives to evaluate):
Affected users / screens / workflows / backend operations (as applicable):
Acceptance criteria:
Validation requirements:
Escalation rules:
Truth sync instructions:
Local truth and operational-context requirements:
Commit boundary and staged-path review:
Security-sensitive:
Task-bound approval evidence (when required):
Acceptance dimensions / criterion IDs (when material):
Specified behavior / intended operation:
Discovered behavior to inventory:
Coverage reconciliation requirements:
Verification revision / worktree state:
Independent challenge / review requirement:
```

## Result Packet

When the Executor finishes, return one Result Packet. It states what actually
happened, which files changed, what validation ran, what remains open, and
what follow-up or truth synchronization is required.

```text
Result Packet
Task ID:
Status:
Summary:
Actual scope:
Files changed:
Architecture impact:
Runtime impact:
Research performed (sources/paths, observations, versions or context, limitations):
Findings applied to design/implementation decisions:
Alternatives and tradeoffs (when material):
Affected screens / interactions / workflows / backend operations validated:
Validation evidence:
Capability resolution and application evidence:
Failures:
Risks:
Unknowns:
Technical debt created:
Technical debt removed:
Architectural drift:
Decisions required:
Recommendation:
AIOS handoff / next action:
Architecture changed:
Repo truth materially changed:
Truth synchronized:
Validation passed:
Actual result:
Scope assessment / source / evidence:
Acceptance evidence / status by criterion:
Specified / discovered / observed reconciliation:
Verification source state (start / tested / final / working tree / environment):
Unchanged consumers / regression surfaces considered:
Independent challenge or review (and relationship to implementer):
Unresolved research questions / source limitations:
```

Validation evidence must distinguish the source of each claim, include an
explicit successful outcome, and list only commands actually executed.
Provenance labels aid audit but do not authenticate the claimed executor or
command. Explicit path scope is checked against reported changed paths; semantic
scope requires an assessment and supporting evidence.

For material work, acceptance evidence is criterion-level rather than a test
count. Each mandatory criterion carries `PASS`, `FAIL`, `BLOCKED`, `SKIPPED`,
or `NOT VERIFIED`, the method, environment, observed result, and provenance.
Do not report simulated, local, staging, or Business Owner evidence as a later
completion state. The Planner / Auditor decides whether the matrix supports
acceptance.

The research fields distinguish the Planner's supplied findings from the
Executor's independent investigation. A source list or statement that research
occurred is not evidence that findings informed the approach. For material UI
or backend work, report the actual screens, states, interactions, operations,
and outcomes observed; include unverified requirements and remaining
uncertainty. A material completion claim without mandatory research evidence or
required outcome evidence remains incomplete for Planner acceptance.

## Evidence exchange

When supplied project truth and evidence do not answer a repository question,
the Planner issues a focused Evidence Request. The human gives it to the
repository-capable Executor. The Executor inspects the bounded scope and returns
an EvidencePacket containing facts, inspected paths, commands, and unknowns; the
human then supplies that packet to the Planner for analysis.

```text
Evidence Packet
Scope:
Inspected paths:
Commands:
Facts:
Unknowns:
```

No additional handoff document is required for ordinary work. The packets are
the user-facing boundaries.

The Executor resolves each selected capability against the skill location named
in the packet, whether that is a native directory such as `.github/skills/`,
`.claude/skills/`, or `.agents/skills/`, an ordinary `skills/` directory, or
manually supplied Markdown. The packet does not carry duplicate skill bodies
and does not depend on automatic discovery or a deterministic code router.
