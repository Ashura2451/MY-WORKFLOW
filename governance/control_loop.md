# Human-mediated workflow

ORCHESTRA has no executable control loop. Its operating loop is a deliberate
exchange of Markdown between a Business Owner, a Planner environment, and an
Executor environment:

1. The Business Owner supplies intent, decisions, project truth, and any prior
   Result Packet to the Planner.
2. The Planner reasons, researches when useful, chooses the next objective,
   selects applicable skills, and writes one Execution Packet.
3. The Business Owner copies that packet into the repository-capable Executor.
4. The Executor reads the local instructions, inspects repository reality,
   implements the approved scope, runs the project's real checks, and writes
   one Result Packet.
5. The Business Owner copies the Result Packet back to the Planner.
6. The Planner audits evidence, distinguishes accepted from unverified work,
   requests remediation or escalation when needed, and selects the next
   objective.

## Gates expressed in Markdown

- Missing or contradictory business authority stops planning.
- Missing repository facts become a bounded Evidence Request, not an invented
  fact.
- Missing load-bearing architecture decisions stop implementation.
- Security, data, release, shared-component, domain, performance, and material
  UI concerns activate their focused skills.
- Material work requires criterion-level evidence. A test count is not visual,
  functional, staging, production, or Business Owner proof.
- The Executor reports evidence; the Planner owns final technical acceptance;
  the Business Owner owns final business approval.
- Remediation is bounded by the packet's scope and stop conditions. The
  Executor may diagnose, fix, and rerun routine failures caused by its own
  changes within that assignment; persistent, pre-existing, unrelated,
  architectural, or scope-expanding failures become an escalation rather than
  a new routine assignment.

## Truth and synchronization

`.aios/vision.md`, `.aios/architecture.md`, and `.aios/repo_truth.md` are the
consumer project's canonical truth artifacts. The Planner never edits them
directly. An authorized truth update is carried in the Execution Packet; the
Executor applies it, validates the diff, and reports the evidence. There is no
metadata-only synchronization command.

`.orchestra/` is installed Executor guidance. It is not project truth and must
not become a second architecture store. Updates are a reviewed copy/update
procedure described in [INSTALL.md](../INSTALL.md); locally modified files are
not silently overwritten.

## Proportionality

A small documentation or isolated source correction can use a short packet,
focused validation, and concise result. Consequential work expands only the
skills, evidence, review, and approval needed for its actual risk. Markdown
guides behavior and interpretation; it does not technically guarantee that an
AI follows every rule.
