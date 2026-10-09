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
    and provenance, architecture, acceptance, and truth synchronization.
11. Complete, remediate, replan, block, or escalate.
12. The Planner specifies authorized truth updates in the Execution Packet;
    the Executor makes and validates repository changes and reports them in
    the ResultPacket.
13. Select next objective.

## Executable Mechanism

```text
python3 -m aios_control prove
python3 -m aios_control inspect-truth --live
python3 -m aios_control sync-repo-truth
python3 -m aios_control demo
```

These are operator/control-plane commands, not Planner actions. The Planner
does not run shell commands or inspect the live repository.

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

Truth freshness:

- Fresh
- Slightly Stale
- Stale
- Unknown

Truth completeness is reported separately as Established, Partial,
Uninitialized, or Unknown. Missing or explicitly uninitialized truth is not
Fresh: the control plane blocks execution until the project truth is
established. Stale or Unknown freshness stops implementation for Executor
inspection and refresh. Slightly Stale (commit moved, layout unchanged) may
continue when that status is supplied and the task permits.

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

- PASS: objective satisfied, scope and architecture respected, required validation performed
- REMEDIATE: bounded retry with evidence of the failure
- ESCALATE: architect or business owner must intervene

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

`tests/test_proof_harness.py` proves the loop without a vendor coding agent, using the reference executor adapter.
