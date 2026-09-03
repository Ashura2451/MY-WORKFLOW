"""Executable AIOS control loop."""

from __future__ import annotations

from .audit import apply_sync, audit_result, should_synchronize
from .contracts import LoopOutcome, Objective, StageRecord, TruthSnapshot
from .executor import ExecutorAdapter
from .policy import (
    assess_risk,
    assess_truth,
    autonomy_rationale,
    classify,
    evaluate_gates,
    form_task_contract,
    route_capabilities,
    risk_rationale,
    select_autonomy,
)

MAX_REMEDIATION_ATTEMPTS = 3


def run_control_loop(
    objective: Objective,
    truth: TruthSnapshot,
    executor: ExecutorAdapter,
    max_remediation: int = MAX_REMEDIATION_ATTEMPTS,
) -> LoopOutcome:
    stages: list[StageRecord] = [
        StageRecord("Objective", "accepted", objective.statement),
    ]

    truth_status = assess_truth(truth)
    stages.append(StageRecord("Truth", truth_status, f"truth status is {truth_status}; canonical artifacts and repository metadata were evaluated"))

    classification = classify(objective)
    stages.append(StageRecord("Classification", classification, classification))

    risk = assess_risk(objective)
    stages.append(StageRecord("Risk", risk, risk_rationale(objective, risk)))

    autonomy = select_autonomy(risk, objective)
    stages.append(StageRecord("Autonomy", autonomy, autonomy_rationale(objective, risk, autonomy)))

    capabilities = route_capabilities(objective, classification, risk, truth_status)
    stages.append(
        StageRecord("Routing", "selected", f"{', '.join(capabilities)}; selected from {classification}, {risk}, and {truth_status}"),
    )

    gate = evaluate_gates(objective, truth_status, risk, autonomy, capabilities)
    if gate:
        gate_id, message = gate
        task = form_task_contract(
            objective, classification, truth_status, risk, autonomy, capabilities
        )
        stages.append(StageRecord("Task Contract", "formed", task.task_id))
        stages.append(StageRecord("Executor Boundary", "not-crossed", f"{gate_id}: {message}"))
        return LoopOutcome(
            status="BLOCKED",
            audit_outcome=None,
            gate=gate_id,
            task=task,
            result=None,
            audit=None,
            attempts=0,
            stages=stages,
            synchronized=False,
            message=message,
        )

    task = form_task_contract(
        objective, classification, truth_status, risk, autonomy, capabilities
    )
    stages.append(StageRecord("Task Contract", "formed", task.task_id))
    stages.append(StageRecord("Executor Boundary", "adapter", getattr(executor, "name", "adapter")))

    last_result = None
    last_audit = None
    attempts = 0
    while attempts < max_remediation:
        attempts += 1
        handle = executor.start(task)
        result = executor.result(handle)
        last_result = result
        stages.append(
            StageRecord(
                "Execution",
                f"attempt-{attempts}",
                result.status,
            )
        )
        stages.append(StageRecord("Result Contract", result.status, result.summary))
        audit = audit_result(task, result)
        last_audit = audit
        stages.append(StageRecord("Audit", audit.outcome, "; ".join(audit.reasons)))

        if audit.outcome == "PASS":
            synchronized = False
            if should_synchronize(task, result, audit):
                apply_sync(result)
                synchronized = True
                stages.append(StageRecord("Synchronization", "applied", "material truth update"))
            else:
                stages.append(StageRecord("Synchronization", "not-required", "no material truth change"))
            return LoopOutcome(
                status="COMPLETE",
                audit_outcome="PASS",
                gate=None,
                task=task,
                result=result,
                audit=audit,
                attempts=attempts,
                stages=stages,
                synchronized=synchronized,
                message="audit passed",
            )

        if audit.outcome == "ESCALATE":
            stages.append(StageRecord("Escalation", "escalated", "; ".join(audit.reasons)))
            return LoopOutcome(
                status="ESCALATED",
                audit_outcome="ESCALATE",
                gate=None,
                task=task,
                result=result,
                audit=audit,
                attempts=attempts,
                stages=stages,
                synchronized=False,
                message="; ".join(audit.reasons),
            )

        stages.append(
            StageRecord(
                "Remediation",
                f"attempt-{attempts}",
                "; ".join(audit.reasons),
            )
        )
        if attempts >= max_remediation:
            stages.append(
                StageRecord(
                    "Escalation",
                    "retry-budget-exhausted",
                    f"attempts={attempts} max={max_remediation}",
                )
            )
            return LoopOutcome(
                status="ESCALATED",
                audit_outcome="ESCALATE",
                gate=None,
                task=task,
                result=result,
                audit=audit,
                attempts=attempts,
                stages=stages,
                synchronized=False,
                message="remediation budget exhausted",
            )

    return LoopOutcome(
        status="ESCALATED",
        audit_outcome="ESCALATE",
        gate=None,
        task=task,
        result=last_result,
        audit=last_audit,
        attempts=attempts,
        stages=stages,
        synchronized=False,
        message="remediation budget exhausted",
    )


def fresh_truth(commit: str = "abc123", layout: str = "layout-v1") -> TruthSnapshot:
    return TruthSnapshot(
        commit=commit,
        layout_signature=layout,
        recorded_commit=commit,
        recorded_layout_signature=layout,
    )
