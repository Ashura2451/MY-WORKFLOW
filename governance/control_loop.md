# Human-mediated workflow

ORCHESTRA has no executable control loop. Its operating model is a small,
human-mediated exchange between a Business Owner, a Planner environment, and
an Executor environment:

1. The Business Owner supplies intent and any available project truth.
2. The Planner researches proportionately, discovers product gaps, compares
   meaningful solutions when needed, and selects one outcome.
3. The Planner gives the Executor an Outcome Brief with success criteria,
   boundaries, risks, and authorization conditions.
4. The Executor inspects the real repository, researches technical questions,
   implements the complete outcome, verifies it, repairs in-scope failures,
   maintains affected local truth, and returns a Completion Report.
5. The Business Owner may request a Planner product-fitness review for a
   consequential outcome, or the Planner may use the report to recommend the
   next outcome. Routine technical completion does not wait for that review.

For a clear, trivial, low-risk task, the owner may send a direct objective to
the Executor. Evidence Requests and Evidence Packets are used only when a
missing repository fact materially affects planning.

## Material UI design pathway

The same human-mediated roles and Outcome Brief / Completion Report carry the
design stages; no service, shared memory, or second orchestration process is
introduced. For meaningful greenfield UI and material redevelopment:

1. The Executor supplies a Design Evidence Packet: an existing-interface
   baseline with affected role/route/state/viewport evidence, or a greenfield
   product and journey inventory without fabricated screenshots.
2. The Planner researches relevant professional references and prepares
   original inspectable compositions through a task-specific Design Proposal.
3. The Business Owner approves the identified revision, requests changes,
   declines it, or explicitly delegates the bounded design decision before
   substantial implementation of a consequential new direction.
4. The Executor implements the approved direction autonomously, preserving
   defined product behavior and established constraints.
5. The Executor returns comparable rendered evidence and journey results. The
   Planner compares them with the baseline and proposal when requested or
   required by the approval boundary; the Business Owner retains consequential
   acceptance authority.

Use the optional handoff blocks in [HANDOFF.md](../HANDOFF.md). This pathway
does not apply to backend-only work, isolated components, or routine
corrections within an applicable approved direction. Existing evidence and
approvals may be reused while still current. If visual tooling is unavailable,
use an annotated layout or wireframe where possible and state the limitation.
Do not infer owner approval or label self-review as independent.

## Gates expressed in Markdown

- Missing or contradictory business authority stops or narrows planning.
- Missing repository facts become a bounded Evidence Request, not an invented
  fact.
- Missing load-bearing architecture or domain knowledge becomes research,
  escalation, or a safe stop.
- Security, data, integration, reliability, AI-product, release, shared,
  domain, performance, and material UI concerns activate only the focused
  skills relevant to the outcome.
- Complete user journeys, persistence, authorization, recovery, and rendered
  behavior are verified when applicable; tests and status codes are supporting
  evidence, not universal proof.
- The Executor reports what was observed. A Planner product-fitness review is
  optional/proportional and does not recreate routine supervision.
- Missing capabilities remain `BLOCKED` or `NOT VERIFIED`.
- Remediation of ordinary failures caused by the change is in scope. Scope,
  architecture, authority, destructive, production, or protected-invariant
  conflicts are escalated with useful evidence.

## Truth and synchronization

`.aios/vision.md`, `.aios/architecture.md`, and `.aios/repo_truth.md` are the
consumer's canonical truth, with separate authority domains. The Planner never
edits them. The Executor updates only affected sections from observed facts
when authorized and preserves contradictions and freshness limitations.

`.orchestra/` contains installed operational context, not project truth. The
conflict-aware procedure in [INSTALL.md](../INSTALL.md) synchronizes it only
when relevant. Consumer `.aios/`, `.orchestra/`, and known provider-specific AI
setup remain local-only; framework Markdown sources remain distributable.

## Proportionality and efficiency

A tiny correction uses focused context, a direct objective or short brief, and
concise checks/reporting. A meaningful outcome uses a complete journey and
criterion-level evidence. Consequential or unfamiliar work expands research,
alternatives, recovery, security, operations, or independent review only where
the risk justifies it.

Prefer deterministic regression checks, compact results, reusable journeys,
targeted agentic exploration, and failure-focused diagnostics. Do not create
worktrees, evidence archives, or repeated Planner rounds without a concrete
isolation, acceptance, regulatory, or recovery reason.

## Escaped-defect learning

When a defect escapes planned checks or acceptance, run a narrow follow-up:

1. record the immediate cause and violated user, business, or safety invariant;
2. identify whether the miss was a requirement gap, omitted discovered
   behavior, inadequate or unexecuted check, misleading evidence, or authority
   failure;
3. establish whether the cause is isolated or shared; trace the violated rule and
   plausible affected consumers, roles, states, integrations, and recovery paths
   as far as evidence indicates exposure, separating confirmed reach from hypotheses;
4. correct the confirmed defect class within authorized scope and add the
   smallest useful regression, criterion, product-gap note, or skill correction;
   verify the original symptom, governing invariant, representative affected
   consumers, and important regressions;
5. synchronize canonical truth or guidance only when the evidence warrants it.

The learning record is evidence for a future outcome, not a new mandatory
process layer.
