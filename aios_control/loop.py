"""Executable AIOS control loop."""

from __future__ import annotations

from dataclasses import asdict

from .audit import apply_sync, audit_result, should_synchronize
from .capabilities import (
    ExecutionPacket,
    build_capability_deliveries,
    build_execution_packet,
    build_result_packet,
)
from .contracts import (
    HumanApproval,
    LoopOutcome,
    Objective,
    StageRecord,
    TaskContract,
    TruthSnapshot,
)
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


def _execution_packet(
    task: TaskContract,
    capabilities: list[str],
    classification: str,
    risk: str,
    truth_status: str,
) -> ExecutionPacket:
    packet = build_execution_packet(
        task_id=task.task_id,
        objective=task.objective,
        approved_scope=task.included_scope,
        approved_paths=task.included_paths,
        excluded_paths=task.excluded_paths,
        selected_capabilities=capabilities,
        capability_deliveries=build_capability_deliveries(
            capabilities,
            f"Selected by policy for {classification} work at {risk} risk with {truth_status} repository truth",
        ),
        key_decisions=[task.architectural_decision or "no load-bearing decision required"],
        project_truth=[".aios/vision.md", ".aios/architecture.md", ".aios/repo_truth.md"],
        repository_evidence=[task.repository_reality],
        truth_sync_instructions=task.truth_sync_instructions,
        acceptance_criteria=task.functional_acceptance_criteria,
        validation_requirements=task.validation_requirements,
        escalation_rules=task.escalation_conditions,
        implementation_constraints=task.constraints,
        security_sensitive=task.security_sensitive,
        planning_basis=[
            f"problem: {task.problem_statement}",
            f"do nothing: {task.do_nothing_consequence}",
            *task.epistemic_notes,
        ],
        requirements=task.requirements,
        alternatives_considered=task.alternatives_considered,
        failure_modes=task.failure_modes,
        implementation_strategy=task.implementation_strategy,
        rollout_strategy=task.rollout_strategy,
        business_decisions_required=task.business_decisions,
        unresolved_blockers=task.unresolved_blockers,
        acceptance_matrix_required=task.acceptance_matrix_required,
        acceptance_requirements=task.acceptance_requirements,
        approval_evidence=(
            asdict(task.human_approval)
            if isinstance(task.human_approval, HumanApproval)
            else None
        ),
    )
    packet.architectural_decision_state = task.architectural_decision_state
    packet.architecture_authorized = task.architecture_authorized
    packet.decision_rationale = task.decision_rationale
    return packet


def _result_packet(result):
    return build_result_packet(result_contract=result)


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
    stages.append(
        StageRecord(
            "Truth",
            truth_status,
            f"truth status is {truth_status}; project truth is {truth.project_truth_state}; "
            "canonical artifacts and repository metadata were evaluated",
        )
    )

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
        execution_packet = _execution_packet(
            task, capabilities, classification, risk, truth_status
        )
        stages.append(StageRecord("Task Contract", "formed", task.task_id))
        stages.append(StageRecord("Execution Packet", "rendered", execution_packet.render_human().splitlines()[0]))
        if task.human_approval is not None:
            stages.append(_human_approval_stage(task.human_approval))
        stages.append(StageRecord("Executor Boundary", "not-crossed", f"{gate_id}: {message}"))
        return LoopOutcome(
            status="BLOCKED",
            audit_outcome=None,
            gate=gate_id,
            task=task,
            result=None,
            execution_packet=execution_packet,
            audit=None,
            attempts=0,
            stages=stages,
            synchronized=False,
            message=message,
        )

    task = form_task_contract(
        objective, classification, truth_status, risk, autonomy, capabilities
    )
    execution_packet = _execution_packet(
        task, capabilities, classification, risk, truth_status
    )
    stages.append(StageRecord("Task Contract", "formed", task.task_id))
    stages.append(StageRecord("Execution Packet", "rendered", execution_packet.render_human().splitlines()[0]))
    if task.human_approval is not None:
        stages.append(_human_approval_stage(task.human_approval))
    stages.append(StageRecord("Executor Boundary", "adapter", getattr(executor, "name", "adapter")))

    last_result = None
    last_audit = None
    attempts = 0
    while attempts < max_remediation:
        attempts += 1
        execution_packet.reset_capability_state()
        try:
            handle = executor.start(execution_packet)
            execution_packet.mark_delivered()
            unacknowledged = execution_packet.acknowledge_capabilities(
                getattr(handle, "acknowledged_capabilities", [])
            )
            if unacknowledged:
                try:
                    executor.cancel(handle)
                except Exception:
                    pass
                error = RuntimeError(
                    "Executor did not acknowledge required capabilities: "
                    + ", ".join(unacknowledged)
                )
                result = _failed_executor_result(task, error)
                result_packet = _result_packet(result)
                stages.append(
                    StageRecord(
                        "Capability Delivery",
                        "unverified",
                        ", ".join(unacknowledged),
                    )
                )
                stages.append(StageRecord("Result Contract", result.status, result.summary))
                stages.append(
                    StageRecord(
                        "Result Packet",
                        result.status,
                        result_packet.render_human().splitlines()[0],
                    )
                )
                stages.append(
                    StageRecord(
                        "Escalation",
                        "capability-delivery-unverified",
                        ", ".join(unacknowledged),
                    )
                )
                return LoopOutcome(
                    status="ESCALATED",
                    audit_outcome="ESCALATE",
                    gate="capability-delivery-unverified",
                    task=task,
                    result=result,
                    execution_packet=execution_packet,
                    result_packet=result_packet,
                    audit=None,
                    attempts=attempts,
                    stages=stages,
                    synchronized=False,
                    message=str(error),
                )
            result = executor.result(handle)
        except Exception as exc:  # pragma: no cover - boundary containment
            result = _failed_executor_result(task, exc)
            stages.append(StageRecord("Execution", f"attempt-{attempts}", "Executor boundary failure"))
            stages.append(StageRecord("Result Contract", result.status, result.summary))
            result_packet = _result_packet(result)
            stages.append(StageRecord("Result Packet", result.status, result_packet.render_human().splitlines()[0]))
            audit = audit_result(task, result)
            last_audit = audit
            stages.append(StageRecord("Audit", audit.outcome, "; ".join(audit.reasons)))
            if audit.outcome == "PASS":
                return LoopOutcome(
                    status="ESCALATED",
                    audit_outcome="ESCALATE",
                    gate=None,
                    task=task,
                    result=result,
                    execution_packet=execution_packet,
                    result_packet=result_packet,
                    audit=audit,
                    attempts=attempts,
                    stages=stages,
                    synchronized=False,
                    message="executor boundary failure escaped into failed result",
                )
            if audit.outcome == "ESCALATE":
                stages.append(StageRecord("Escalation", "escalated", "; ".join(audit.reasons)))
                return LoopOutcome(
                    status="ESCALATED",
                    audit_outcome="ESCALATE",
                    gate=None,
                    task=task,
                    result=result,
                    execution_packet=execution_packet,
                    result_packet=result_packet,
                    audit=audit,
                    attempts=attempts,
                    stages=stages,
                    synchronized=False,
                    message="; ".join(audit.reasons),
                )
            stages.append(StageRecord("Remediation", f"attempt-{attempts}", "; ".join(audit.reasons)))
            if attempts >= max_remediation:
                stages.append(StageRecord("Escalation", "retry-budget-exhausted", f"attempts={attempts} max={max_remediation}"))
                return LoopOutcome(
                    status="ESCALATED",
                    audit_outcome="ESCALATE",
                    gate=None,
                    task=task,
                    result=result,
                    execution_packet=execution_packet,
                    result_packet=result_packet,
                    audit=audit,
                    attempts=attempts,
                    stages=stages,
                    synchronized=False,
                    message="remediation budget exhausted",
                )
            continue

        last_result = result
        result_packet = _result_packet(result)
        stages.append(
            StageRecord(
                "Execution",
                f"attempt-{attempts}",
                result.status,
            )
        )
        stages.append(StageRecord("Result Contract", result.status, result.summary))
        stages.append(StageRecord("Result Packet", result.status, result_packet.render_human().splitlines()[0]))
        audit = audit_result(task, result)
        last_audit = audit
        stages.append(StageRecord("Audit", audit.outcome, "; ".join(audit.reasons)))

        if audit.outcome == "PASS":
            synchronized = False
            if should_synchronize(task, result, audit):
                apply_sync(result)
                result_packet = _result_packet(result)
                if result.truth_synchronized:
                    synchronized = True
                    stages.append(StageRecord("Synchronization", "applied", "material truth update verified"))
                else:
                    stages.append(StageRecord("Synchronization", "failed", "insufficient truth synchronization evidence"))
                    return LoopOutcome(
                        status="ESCALATED",
                        audit_outcome="ESCALATE",
                        gate=None,
                        task=task,
                        result=result,
                        execution_packet=execution_packet,
                        result_packet=result_packet,
                        audit=audit,
                        attempts=attempts,
                        stages=stages,
                        synchronized=False,
                        message="truth synchronization required but failed: insufficient evidence",
                    )
            else:
                stages.append(StageRecord("Synchronization", "not-required", "no material truth change"))
            return LoopOutcome(
                status="COMPLETE",
                audit_outcome="PASS",
                gate=None,
                task=task,
                result=result,
                execution_packet=execution_packet,
                result_packet=result_packet,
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
                execution_packet=execution_packet,
                result_packet=result_packet,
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
                execution_packet=execution_packet,
                result_packet=result_packet,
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
        execution_packet=execution_packet,
        result_packet=_result_packet(last_result) if last_result else None,
        audit=last_audit,
        attempts=attempts,
        stages=stages,
        synchronized=False,
        message="remediation budget exhausted",
    )


def _failed_executor_result(task, exc: Exception):
    from .contracts import ResultContract

    return ResultContract(
        task_id=task.task_id,
        status="Failed",
        summary="Executor boundary failure: execution did not produce a governed Result Contract.",
        actual_scope=[],
        files_changed=[],
        architecture_impact="none",
        runtime_impact="none",
        validation_evidence=[
            {
                "command": "executor-boundary",
                "status": "failed",
                "observed": True,
                "observed_by": "control-plane",
                "capability": "executor",
                "exit_code": 1,
                "summary": "Executor raised an unexpected exception before returning a Result Contract.",
            }
        ],
        failures=[f"executor exception: {type(exc).__name__}: {exc}"],
        risks=["Executor boundary failure"],
        unknowns=["Executor did not return structured validation or repository evidence."],
        technical_debt_created="Unknown",
        technical_debt_removed="None",
        architectural_drift="NONE",
        decisions_required=[],
        recommendation="Remediate",
        aios_handoff={
            "executor_failed": True,
            "repository_truth_refresh_required": True,
            "truth_sync_requested": False,
            "truth_sync_applied": False,
            "truth_sync_verified": False,
        },
        validation_passed=False,
        truth_synchronized=False,
        scope_assessment="unassessed",
        scope_assessment_source="unsupported",
        scope_assessment_evidence=[],
    )


def fresh_truth(commit: str = "abc123", layout: str = "layout-v1") -> TruthSnapshot:
    return TruthSnapshot(
        commit=commit,
        layout_signature=layout,
        recorded_commit=commit,
        recorded_layout_signature=layout,
        project_truth_state="Established",
    )


def _human_approval_stage(approval: object) -> StageRecord:
    if not isinstance(approval, HumanApproval):
        return StageRecord(
            "Human Approval",
            "malformed",
            "Approval evidence is not a valid HumanApproval record.",
        )
    return StageRecord(
        "Human Approval",
        approval.decision,
        f"approved by {approval.approved_by}: {approval.rationale}",
    )
