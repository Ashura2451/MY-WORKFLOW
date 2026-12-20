# ORCHESTRA Handoff

This is the human transport boundary between independent Planner and Executor
environments. It is not canonical project truth, a runtime protocol, or a
second orchestration model. Manual Markdown delivery is always supported.

The default flow is:

```text
Business Owner → Outcome Brief → Executor → Completion Report
       ↑                                      ↓
       └──── optional product-fitness review / next outcome ────┘
```

Routine implementation does not wait for Planner approval. A Planner review is
optional and proportional, or required only when the Business Owner chooses a
consequential product/acceptance boundary.

## Outcome Brief

Use one brief for one meaningful user or system outcome. Omit fields that are
not applicable; do not split ordinary implementation work into separate
briefs merely because it crosses files or layers.

```text
OUTCOME BRIEF
Outcome ID:
Parent outcome / split reason (only when genuinely split):
Intended user or system capability:
Context and current evidence (with source/freshness):
Explicit requirements:
Essential implied requirements:
Optional enhancements / explicit exclusions:
Critical user journeys and relevant states:
Product-gap findings and dispositions:
Observable success criteria / required evidence:
Settled decisions and meaningful alternatives:
Assumptions / unresolved questions:
Required capabilities or Executor research questions:
Capability resolution expectations: selected capability | resolved path or MISSING | applied decision/check | evidence or limitation
Consequential authorization evidence, if required:
Approved constraints and authorization boundaries:
Stop, escalation, rollback, and recovery conditions:
Truth-sync instruction, if explicitly authorized:
Source identity / stale-handoff check:
END OUTCOME BRIEF
```

The brief states the result to achieve, not a prescribed coding sequence. The
Executor inspects the repository, researches technical details, resolves
ordinary dependencies, and reports any material conflict or limitation.

The Outcome ID is traceability metadata, not a mandate for source-file naming
or component boundaries. Permanent code should use durable responsibility-based
names; research, historical, externally specified, or deliberately isolated
experimental identifiers may remain where their identity is part of the
evidence or contract.

For a comprehensive rationalization outcome, state the repository boundary,
explicit Business Owner authorization, protected behavior/data/compatibility
constraints, and required evidence. This is optional for ordinary outcomes and
does not create a per-step approval loop.

## Completion Report

Return one report after the Executor's complete technical attempt. It may be
short for trivial work and detailed for consequential work.

```text
COMPLETION REPORT
Outcome ID / parent outcome:
Status: Completed | Completed with Follow-up Required | Partially Completed |
        Blocked | Failed | Cancelled
Delivered capability:
Actual scope and exclusions:
Meaningful technical decisions / alternatives:
Research performed, findings applied, and limitations:
Files changed:
Architecture / runtime / data impact:
User journeys or system operations actually exercised:
Validation commands actually run and results:
Criterion evidence: criterion ID | status | method | environment | observed result | provenance
Specified / discovered / observed reconciliation:
Failures, bounded recovery, and remaining risks:
Unverified requirements and missing capabilities:
Design Evidence Packet / baseline artifact references, if applicable:
Approved Design Proposal revision and Business Owner decision, if applicable:
Final rendered evidence package and comparison result, if applicable:
Capability resolution and application: selected capability | resolved path or MISSING | applied decision/check | evidence or limitation
Truth files / operational context synchronized:
Verification source state: start | tested | final | working tree/diff | environment
Unchanged consumers / regression surfaces considered:
Independent challenge or review, or explicitly unavailable:
Decisions requiring Business Owner authorization:
Technical debt / cleanup performed or deferred:
Next safe action:
END COMPLETION REPORT
```

Validation evidence lists only commands actually executed. A criterion is not
`PASS` without an observed result and provenance. Use `BLOCKED` or `NOT
VERIFIED` when browser, mobile, staging, production, external service,
credentials, domain expertise, or owner evidence was unavailable. Do not
present a report as independent proof merely because it has structured fields.

For rationalization, the Completion Report must also distinguish retained,
consolidated, retired, compatibility-preserved, isolated, and protected
material, and state whether normal workflows recreated retired artifacts.

## Evidence Request and Evidence Packet

Use this optional exchange when the Planner lacks a repository fact needed for
a planning decision. It is not a routine implementation loop.

```text
EVIDENCE REQUEST
Question / fact needed:
Why it matters:
Bounded paths, symbols, or operations to inspect:
Return format:
Stopping bound:
END EVIDENCE REQUEST

EVIDENCE PACKET
Question addressed:
Inspected paths and commands:
Observed facts:
Relevant runtime/test observations:
Unknowns, contradictions, and limitations:
Source revision / working-tree identity:
END EVIDENCE PACKET
```

## Material UI design pathway

This is an optional extension to the existing Outcome Brief and Completion
Report, not a second control loop. Use it for meaningful greenfield UI and
material redevelopment or redesign. The normal human-mediated sequence is:

```text
Executor baseline evidence → Planner research and original compositions
       → Business Owner decision → Executor implementation
       → Executor implementation evidence → comparative acceptance
```

A new basic business website can need this deliberate direction despite modest
engineering complexity. A complex platform may need wider role/state coverage
and more representative compositions. Do not use the full pathway for backend-
only work, isolated components, or routine corrections within an applicable
approved design. Reuse current evidence and owner-approved direction while
their scope, source revision, and relevant behavior remain unchanged.

### Design Evidence Packet (Executor → Planner)

For an existing interface, provide an organized, proportionate baseline:
affected product areas; roles and permissions; routes/screens and user tasks;
reachable relevant states; navigation and return paths; representative
screenshots at supported, decision-relevant viewport/device sizes; existing
design conventions and source-of-truth locations; known gaps; and the exact
source revision and environment observed. Include a route/state inventory
that maps each screenshot to its route, role, state, viewport, and capture
context. Label inaccessible, untested, or unavailable states instead of
implying coverage.

Use synthetic accounts and records. Exclude secrets and personal, customer,
employee, financial, or other sensitive information. Prefer a safe
non-production environment; if an authorized capture cannot avoid real data,
redact it before transport and document the limitation. A capture must reflect
the real running interface and state. Inspect the files before relying on them.

A directory or one ZIP may carry the package. Use a single coherent archive
when it materially helps transport or review, not as a ritual for every task.
Do not create duplicate raw evidence archives for routine work. If visual
capture is unavailable, state why and return the factual route/state inventory
that can be established.

For greenfield work, provide the intended users, roles, tasks, journeys,
information architecture, content model, brand constraints, platform and
device expectations, accessibility needs, and required interaction states.
Do not invent before-build screenshots.

```text
DESIGN EVIDENCE PACKET
Outcome / scope:
Baseline type: EXISTING INTERFACE | GREENFIELD
Source revision / environment:
Affected areas:
Role / permission:
Route / screen / user task:
Reachable state / interaction:
Viewport / device:
Screenshot or artifact reference:
Navigation / return path:
Existing design conventions / token sources:
Known gaps / unavailable states:
Synthetic-data and redaction confirmation:
Unobserved behavior / limitations:
END DESIGN EVIDENCE PACKET
```

### Design Proposal (Planner → Business Owner → Executor)

The Planner uses the packet and approved product context to research relevant
professional product/design references and develop product-specific visual
direction. The proposal identifies the sources actually inspected, what was
learned, adopted or rejected and why, the selected direction, meaningful
alternatives when consequential, and original inspectable composition targets
for the material screens. Include hierarchy, major regions, typography and
imagery relationships, content density, primary actions, navigation,
responsive transformations, applicable states, accessibility, and behavior
that must be preserved. A mood board, palette, adjectives, URL list, or generic
`DESIGN.md` alone is not an adequate composition proposal.

Where motion or advanced interactions materially define the experience,
include an inspectable temporal proposal (prototype, short video, storyboard,
or annotated state sequence) with triggers, timing, transitions, reduced-motion
behavior and interruption/recovery intent. A still composition cannot by
itself communicate or authorize consequential temporal design. Such artifacts
are conditional, not a requirement for every website or small UI correction.

Attach actual visual artifacts when available. If image/design tools are
unavailable, use annotated layouts, wireframes, or equivalent inspectable
specifications and identify the limitation. Do not claim an image, prototype,
reference, or visual inspection that did not occur. The task-specific proposal
is not the project's persistent `DESIGN.md`; create/update that file only
when the approved direction establishes durable shared product guidance.

```text
DESIGN PROPOSAL
Outcome / scope:
Proposal revision / artifact references:
Product outcome and users:
Baseline evidence reviewed:
References actually inspected:
Findings adopted / rejected and rationale:
Selected direction:
Material alternatives and tradeoffs:
Original composition targets / visual artifacts:
Motion / interaction sequence or prototype reference (when material):
Responsive and device-specific intent:
Content, interaction, accessibility and state intent:
Existing behavior / invariants to preserve:
Open assumptions / unavailable evidence:
END DESIGN PROPOSAL
```

### Business Owner design decision

Before substantial production implementation of a consequential new visual
direction, the Business Owner explicitly approves the identified proposal
revision, requests changes, declines it, or delegates a bounded design
decision. The record must identify the proposal and approved scope. Silence,
AI-generated text, a general positive reaction, or an unrelated historical
decision is not approval. Existing applicable approved direction, routine
corrections, and explicitly delegated decisions do not require repeated
approval.

```text
DESIGN DECISION
Proposal revision:
Decision: APPROVED | CHANGES REQUESTED | DECLINED | DELEGATED
Approved scope / surfaces:
Conditions / constraints:
Decision by: Business Owner or authorized delegate
Decision context / date:
END DESIGN DECISION
```

### Implementation evidence and comparison (Executor → Planner / Business Owner)

For material UI outcomes, capture the actual implemented experience at
comparable affected routes, roles, reachable states, and viewports. Include a
matching route/state inventory, source revision, environment, synthetic
identity, and inspected screenshot or artifact references. Compare against
both the original baseline and the approved proposal. Identify faithful
compositions, material deviations, preserved or changed behavior, and
unverified areas. A screenshot set does not replace interaction and journey
verification. Functional acceptance, visual acceptance, and Business Owner
approval remain separate states. Planner comparative review is requested or
used at the established consequential boundary; it is not routine technical
supervision and is not independent when the same reasoning thread prepared
the proposal.

```text
IMPLEMENTATION EVIDENCE PACKAGE
Outcome / approved proposal revision:
Implemented source revision / environment:
Affected roles / routes / user tasks:
Route / screen / role / state / viewport:
Screenshot or artifact reference:
Interaction / journey actually exercised:
Temporal behavior / reduced-motion / alternate-input evidence (when material):
Comparison with baseline:
Fidelity to approved composition:
Material deviations / disposition:
Synthetic-data and redaction confirmation:
Unverified states / unavailable captures:
END IMPLEMENTATION EVIDENCE PACKAGE
```

## Legacy handoff compatibility

Older installations may call an Outcome Brief an `Execution Packet` and a
Completion Report a `Result Packet`. Those names are compatibility aliases,
not separate lifecycles. On upgrade, preserve owner-authored content, map the
old fields into the lighter formats, and remove only confirmed framework-owned
instructions that require routine Planner approval or technical ratification.
