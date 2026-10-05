"""Executor adapter boundary.

AIOS Control Plane -> Executor Adapter -> Actual Executor

Core code must not branch on vendor identity. Provider-specific translation
belongs in a dedicated adapter module, not in the control plane.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from .capabilities import ExecutionPacket
from .contracts import ResultContract


@dataclass
class ExecutionHandle:
    task_id: str
    adapter_name: str
    state: str = "started"
    acknowledged_capabilities: list[str] = field(default_factory=list)


class ExecutorAdapter(Protocol):
    name: str

    def start(self, packet: ExecutionPacket) -> ExecutionHandle: ...

    def status(self, handle: ExecutionHandle) -> str: ...

    def result(self, handle: ExecutionHandle) -> ResultContract: ...

    def cancel(self, handle: ExecutionHandle) -> None: ...


class ReferenceExecutor:
    """In-process reference adapter for deterministic proof and local use.

    It is not a vendor adapter. Callers supply scripted Result Contracts.
    """

    name = "reference"

    def __init__(self, results: list[ResultContract] | None = None):
        self._results = list(results or [])
        self._index = 0
        self._handles: dict[str, ExecutionHandle] = {}
        self.started_tasks: list[str] = []
        self.cancelled: list[str] = []

    def queue(self, result: ResultContract) -> None:
        self._results.append(result)

    def start(self, packet: ExecutionPacket) -> ExecutionHandle:
        if not isinstance(packet, ExecutionPacket):
            raise TypeError("executor adapters accept ExecutionPacket only")
        task_id = packet.task_id or "execution-packet"
        acknowledged_capabilities = list(packet.selected_capabilities)
        handle = ExecutionHandle(
            task_id=task_id,
            adapter_name=self.name,
            acknowledged_capabilities=acknowledged_capabilities,
        )
        self._handles[task_id] = handle
        self.started_tasks.append(task_id)
        return handle

    def status(self, handle: ExecutionHandle) -> str:
        if handle.task_id in self.cancelled:
            return "cancelled"
        known = self._handles.get(handle.task_id)
        if known is None:
            return "unknown"
        return known.state

    def result(self, handle: ExecutionHandle) -> ResultContract:
        if handle.task_id in self.cancelled:
            raise RuntimeError("execution cancelled")
        if self._index >= len(self._results):
            raise RuntimeError("reference executor has no queued result")
        result = self._results[self._index]
        self._index += 1
        handle.state = "completed"
        return result

    def cancel(self, handle: ExecutionHandle) -> None:
        self.cancelled.append(handle.task_id)
        handle.state = "cancelled"
        if handle.task_id in self._handles:
            self._handles[handle.task_id].state = "cancelled"


def successful_result(
    task_id: str,
    files_changed: list[str] | None = None,
    validation_commands: list[str] | None = None,
    architecture_changed: bool = False,
    drift: str = "NONE",
    validation_passed: bool = True,
    failures: list[str] | None = None,
    extra_files: list[str] | None = None,
) -> ResultContract:
    files = list(files_changed or ["docs/note.md"])
    if extra_files:
        files.extend(extra_files)
    commands = validation_commands or ["scripts/validate_aios_v2.sh"]
    evidence = []
    for command in commands:
        normalized = str(command).strip()
        capability = "check"
        if any(token in normalized.lower() for token in ("pytest", "unittest", "test")):
            capability = "test"
        elif any(token in normalized.lower() for token in ("verify", "smoke", "browser")):
            capability = "verify"
        elif any(token in normalized.lower() for token in ("review", "audit")):
            capability = "review"
        evidence.append(
            {
                "command": normalized,
                "status": "passed" if validation_passed else "failed",
                "observed": True,
                "observed_by": "reference-simulation",
                "evidence_origin": "reference-simulation",
                "capability": capability,
                "exit_code": 0 if validation_passed else 1,
                "result": "pass" if validation_passed else "fail",
            }
        )
    return ResultContract(
        task_id=task_id,
        status="Completed" if validation_passed and drift == "NONE" else "Failed",
        summary="Scripted reference execution.",
        actual_scope=files,
        files_changed=files,
        architecture_impact="changed" if architecture_changed else "none",
        runtime_impact="none",
        validation_evidence=evidence,
        failures=failures or ([] if validation_passed else ["required validation failed"]),
        risks=["None identified"] if validation_passed else ["Validation failed"],
        unknowns=["None identified"] if validation_passed else ["Validation failure root cause may require follow-up."],
        technical_debt_created="None",
        technical_debt_removed="None",
        architectural_drift=drift,
        decisions_required=[],
        recommendation="Accept" if validation_passed and drift == "NONE" else "Remediate",
        aios_handoff={
            "objective_completed": validation_passed and drift == "NONE",
            "repository_truth_refresh_required": architecture_changed,
            "architecture_drift_present": drift != "NONE",
            "truth_sync_requested": False,
            "truth_sync_applied": False,
            "truth_sync_verified": False,
        },
        architecture_changed=architecture_changed,
        repo_truth_materially_changed=architecture_changed,
        truth_synchronized=False,
        validation_passed=validation_passed,
        scope_assessment="within-scope",
        scope_assessment_source="reference-simulation",
        scope_assessment_evidence=["ReferenceExecutor's scripted result fixture."],
    )
