# Control Loop

> Governance procedure. The executable mechanism is `aios_control`. This file is not canonical truth.

1. Receive objective.
2. Establish truth.
3. Classify work.
4. Assess risk.
5. Determine autonomy.
6. Select required capabilities.
7. Create the internal Task Contract and render one Execution Packet.
8. Deliver selected capability instructions inline and require adapter acknowledgements.
9. Collect the Result Contract and render one Result Packet.
10. Audit.
11. Complete, remediate, replan, block, or escalate.
12. Synchronize truth.
13. Select next objective.

## Executable Mechanism

```text
python3 -m aios_control prove
python3 -m aios_control inspect-truth --live
python3 -m aios_control demo
```

`run_control_loop()` records stage evidence, forms the internal Task Contract,
passes an Execution Packet to the generic adapter, verifies per-capability
acknowledgements, audits the Result Contract, and exposes the Result Packet.
Missing required acknowledgements cancel the adapter handle and escalate without
continuing execution.

For initialized consumer repositories, `orchestra init` also generates the
versioned `.orchestra/` Executor context. `orchestra sync` refreshes unchanged
generated files, restores missing files, and reports local edits as conflicts;
it never updates `.aios/` truth.

Truth freshness:

- Fresh
- Slightly Stale
- Stale
- Unknown

Stale or Unknown truth stops implementation for inspection and refresh. Slightly Stale (commit moved, layout unchanged) may continue.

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

The Planner identifies required canonical-truth changes and transports them as
Truth Sync Instructions; it does not mutate repository files. The Executor
applies authorized updates to `.aios/vision.md`, `.aios/architecture.md`, or
`.aios/repo_truth.md`, validates the resulting diff, and reports the evidence.
Truth artifacts are updated only after PASS when architecture or repository
reality changed materially. Documentation-only work does not rewrite canonical
truth.

## Proof Harness

`tests/test_proof_harness.py` proves the loop without a vendor coding agent, using the reference executor adapter.
