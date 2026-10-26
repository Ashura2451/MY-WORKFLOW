# Control Loop

> Governance procedure. The executable mechanism is `aios_control`. This file is not canonical truth.

1. Receive objective and supplied project truth.
2. Assess supplied truth and transported evidence; when repository facts are
   missing, the Planner sends a bounded Evidence Request through the human to
   the Executor and reasons from the returned EvidencePacket.
3. Classify work.
4. Assess risk.
5. Determine autonomy.
6. Select required capabilities.
7. Assess architecture and technology fitness when the objective or project
   evidence warrants it; resolve material uncertainty proportionally, then
   create the internal Task Contract and render one Execution Packet.
8. Deliver the Execution Packet and require adapter acknowledgements for its
   selected capabilities; the executor resolves full instructions from its
   project-local context.
9. Collect the Result Contract and render one Result Packet.
10. Audit task identity, declared scope and its evidence, validation evidence
    and provenance, criterion-level acceptance, architecture, and truth
    synchronization.
11. Complete, remediate, replan, block, or escalate.
12. The Planner specifies authorized truth updates in the Execution Packet;
    the Executor makes and validates repository changes and reports them in
    the ResultPacket.
13. Select next objective.

## Executable Mechanism

```text
python3 -m aios_control prove
python3 -m aios_control verify-install
python3 -m aios_control inspect-truth --live
python3 -m aios_control sync-repo-truth
python3 -m aios_control demo
```

These are operator/control-plane commands, not Planner actions. The Planner
does not run shell commands or inspect the live repository.

`prove` runs the complete deterministic proof suite only from an ORCHESTRA
source checkout. It is not available from a wheel. `verify-install` is for a
clean wheel installation outside the source checkout and runs only the bundled
installed-package smoke tests; it does not imply that the complete governance
proof suite passed. The command output names the scope and test count.

`run_control_loop()` records stage evidence, forms the internal Task Contract,
passes an Execution Packet to the generic adapter, verifies per-capability
acknowledgements, audits the Result Contract, and exposes the Result Packet.
Missing required acknowledgements cancel the adapter handle and escalate without
continuing execution.

For initialized consumer repositories, `orchestra init` also generates the
versioned `.orchestra/` Executor context. `orchestra sync` refreshes unchanged
generated files, restores missing files, and reports local edits as conflicts;
it never updates `.aios/` truth.

`orchestra sync-repo-truth` is a separate, explicit operator operation. It
refreshes only the commit and layout metadata in `.aios/repo_truth.md` from
observable Git/filesystem evidence, creating a clearly partial scaffold when
that file is missing. It does not establish project semantics, compare the
implementation with intended architecture, or modify `.aios/vision.md` or
`.aios/architecture.md`. Treat any evidence of an architecture conflict as
`ARCHITECTURE DECISION REQUIRED`; metadata synchronization is not approval.

## Recovering Incomplete or Conflicting Truth

Keep three operations distinct:

1. **Metadata refresh:** the operator may run `orchestra sync-repo-truth` to
   update only deterministic commit/layout metadata. A newly created or partial
   `.aios/repo_truth.md` remains incomplete after this command; do not treat
   `Fresh` metadata as proof of semantic conformance.
2. **Semantic repository-truth assessment:** the Executor answers a bounded
   Planner Evidence Request by inspecting the named repository evidence and
   returning an EvidencePacket with inspected paths, commands, facts, and
   unknowns. The Planner compares those observations with the intended
   architecture and records contradictions separately from missing metadata.
3. **Authorized intended-architecture change:** when evidence conflicts with
   `.aios/architecture.md`, stop the affected engineering work. The Planner /
   Architect evaluates the alternatives and routes any consequential business
   choice to the Business Owner. Record the ratified decision, rationale,
   consequences, and approval in the existing `.aios/decisions/` area using
   the architectural decision contract; link or summarize it in the
   Architecture Decisions and Evolution section of `.aios/architecture.md`.
   Repository evidence alone never changes that decision.

After authorization, the Planner issues a bounded `truth-sync` objective with
explicit Truth Sync Instructions, exact canonical target paths, the decided
architecture and its rationale. The executable gate permits this narrow
maintenance work through Stale or Unknown repository truth only when
instructions and canonical targets are present; including
`.aios/architecture.md` also requires an authorized, decided architecture
state, a named decision, and a rationale. It does not permit `.aios/vision.md`
to be rewritten through this path. The instructions are transported in the
existing Execution Packet.

The Executor applies only the authorized changes, preserves unresolved
operational unknowns, validates the diff and relevant evidence, and reports
the decision reference, changed paths, and verification in the Result Packet.
Refresh metadata separately if needed, inspect the resulting truth state, and
resume blocked engineering only after the Planner confirms the architectural
decision and required repository observations are established. If approval or
evidence is missing, stop safely. The control plane checks declared
authorization fields and scope; it does not cryptographically authenticate an
approver or independently parse the decision record.

Truth freshness:

- Fresh
- Slightly Stale
- Stale
- Unknown

Truth completeness is reported separately as Established, Partial,
Uninitialized, or Unknown. Missing or explicitly uninitialized truth is not
Fresh: the control plane blocks ordinary implementation until the project
truth is established. Stale or Unknown freshness also permits only the
explicitly scoped truth-maintenance path above; it does not waive architecture
authorization. Slightly Stale (commit moved, layout unchanged) may continue
when that status is supplied and the task permits.

Critical risk remains A0 and cannot cross the executor boundary without a
task-bound Human Approval record whose fingerprint matches the objective.
The record is carried within the existing Execution Packet; it does not add a
packet type. A task or objective change invalidates the prior record.

Modernization and architecture-fitness review is proportional, not a mandatory
phase. Record that no material concern was identified for small isolated work;
perform deeper comparison when the task touches, depends on, or has credible
evidence of a poor-fit technical choice.

## Gates

Implementation must stop and route elsewhere when:

- a load-bearing architectural decision is Unknown or Conflicted
- repository truth is Stale or Unknown
- required inputs lack a named source on load-bearing work
- critical risk requires approval
- a required capability is unavailable
- security-sensitive uncertainty is high
- acceptance criteria cannot be proven

## Audit Outcomes

- PASS: objective satisfied, scope and architecture respected, required
  validation and every mandatory acceptance dimension have attributable proof
- REMEDIATE: bounded retry with evidence of the failure
- ESCALATE: architect or business owner must intervene

## Proportional acceptance

Routing inspects objective characteristics in addition to manually supplied
capability names. Material UI selects design guidance; security-sensitive,
shared-component, migration, operational/release, specialized-domain, and
performance work selects the corresponding focused capability. A trivial task
does not inherit the whole framework. The required acceptance matrix remains
proportional and a simulated or missing record cannot masquerade as live proof.

## Bounded Remediation

Default maximum remediation attempts: 3.

```text
attempt 1 -> remediate
attempt 2 -> remediate
attempt 3 -> escalate
```

A fourth autonomous attempt is prohibited.

## Synchronization

The Planner identifies required canonical-truth changes from supplied truth and
transported evidence, then sends Truth Sync Instructions in the Execution
Packet; it does not inspect or mutate repository files. The Executor applies
authorized updates to `.aios/vision.md`, `.aios/architecture.md`, or
`.aios/repo_truth.md`, validates the resulting diff, and reports evidence in
the ResultPacket. The operator metadata command above does not replace this
authorized truth-sync process or make semantic repository observations.
Truth artifacts are updated only after PASS when architecture or repository
reality changed materially. Documentation-only work does not rewrite canonical
truth.

## Proof Harness

`tests/test_proof_harness.py` proves the loop without a vendor coding agent,
using the reference executor adapter. The installed smoke suite is a narrower
distribution/resource check, not a substitute for this complete suite.
