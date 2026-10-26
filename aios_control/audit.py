"""AIOS audit and materiality-based truth synchronization."""

from __future__ import annotations

from pathlib import PurePosixPath

from .acceptance import audit_acceptance
from .contracts import AuditFinding, ResultContract, TaskContract
from .policy import validation_for_risk


def audit_result(task: TaskContract, result: ResultContract) -> AuditFinding:
    reasons: list[str] = []
    task_identity_matches = result.task_id == task.task_id
    if not task_identity_matches:
        reasons.append(
            f"result task ID `{result.task_id}` does not match task ID `{task.task_id}`"
        )
    missing = result.missing_fields(require_files_changed=_requires_changed_files(task, result))
    if missing:
        reasons.append(f"incomplete Result Contract: {', '.join(missing)}")

    criterion_audit = audit_acceptance(task, result)
    if not criterion_audit.satisfied:
        reasons.extend(criterion_audit.reasons)

    scope_respected, scope_evidence_status = _scope_assessment(task, result)
    if not scope_respected:
        reasons.append("scope is outside the approved paths or lacks sufficient assessment evidence")

    required = set(task.validation_requirements)
    # Commands may be capability names or script paths; require each
    # validation capability to appear in evidence either as itself or mapped.
    validation_performed = _validation_performed(required, result)
    validation_evidence_status = _validation_evidence_status(required, result)
    if not validation_performed:
        reasons.append("required validation not performed")

    validation_ok = result.validation_passed and not result.failures
    if not validation_ok:
        reasons.append("validation failed")

    drift = result.architectural_drift not in {"", "NONE", "none", "None"}
    architecture_respected = not drift
    if result.architecture_changed and not _architecture_change_authorized(task):
        architecture_respected = False
        reasons.append("architecture changed beyond Task Contract")
    if drift:
        reasons.append("architectural drift reported")

    objective_satisfied = (
        result.status in {"Completed", "Completed with Follow-up Required"}
        and validation_ok
        and validation_performed
        and not drift
        and task_identity_matches
        and scope_respected
        and not missing
        and criterion_audit.satisfied
    )
    if not objective_satisfied and "validation failed" not in reasons and not drift:
        reasons.append("objective not satisfied")

    truth_accurate = not result.repo_truth_materially_changed or result.truth_synchronized
    if result.repo_truth_materially_changed and not result.truth_synchronized:
        reasons.append("repository truth materially changed without synchronization")

    ownership_preserved = ".aios/vision.md" not in result.files_changed or "vision" in " ".join(
        task.included_scope
    ).lower()
    # Executors may update repo_truth when authorized by sync; vision/architecture
    # require explicit scope.
    if ".aios/architecture.md" in result.files_changed and not _architecture_change_authorized(
        task
    ):
        ownership_preserved = False
        reasons.append("canonical architecture edited without authorization")

    unnecessary_complexity = "unnecessary complexity" in result.summary.lower()
    acceptance = objective_satisfied and scope_respected and architecture_respected
    security = any("security" in failure.lower() for failure in result.failures)

    if not task_identity_matches:
        outcome = "REMEDIATE"
    elif drift and result.architecture_changed:
        outcome = "ESCALATE"
        reasons.append("material architectural drift requires architect")
    elif not architecture_respected or not ownership_preserved:
        outcome = "ESCALATE"
    elif not validation_ok or not validation_performed or not scope_respected or not criterion_audit.satisfied:
        outcome = "REMEDIATE"
    elif result.repo_truth_materially_changed and not result.truth_synchronized:
        outcome = "REMEDIATE"
    elif missing:
        outcome = "REMEDIATE"
    elif objective_satisfied:
        outcome = "PASS"
        reasons = ["audit passed"]
    else:
        outcome = "REMEDIATE"

    safe = outcome == "PASS"
    return AuditFinding(
        objective_satisfied=objective_satisfied,
        scope_respected=scope_respected,
        architecture_respected=architecture_respected,
        repository_truth_accurate=truth_accurate,
        canonical_ownership_preserved=ownership_preserved,
        unnecessary_complexity=unnecessary_complexity,
        acceptance_criteria_satisfied=acceptance,
        required_validation_performed=validation_performed,
        security_or_regression_concern=security,
        technical_debt_impact=result.technical_debt_created,
        architectural_drift=result.architectural_drift,
        safe_continuation=safe,
        outcome=outcome,
        reasons=reasons,
        task_identity_matches=task_identity_matches,
        scope_evidence_status=scope_evidence_status,
        validation_evidence_status=validation_evidence_status,
        acceptance_matrix_status=("not-required" if not criterion_audit.required else ("pass" if criterion_audit.satisfied else "blocked")),
        acceptance_evidence_status=criterion_audit.status_by_criterion,
    )


def _architecture_change_authorized(task: TaskContract) -> bool:
    return (
        task.architecture_authorized
        and task.architectural_decision_state == "Decided"
    )


def _scope_assessment(task: TaskContract, result: ResultContract) -> tuple[bool, str]:
    changed_paths = [_safe_relative_path(item) for item in result.files_changed]
    if any(path is None for path in changed_paths):
        return False, "unsupported"

    allowed_paths = [_safe_relative_path(item) for item in task.included_paths]
    excluded_paths = [_safe_relative_path(item) for item in task.excluded_paths]
    if any(path is None for path in (*allowed_paths, *excluded_paths)):
        return False, "unsupported"

    changed = [path for path in changed_paths if path is not None]
    allowed = [path for path in allowed_paths if path is not None]
    excluded = [path for path in excluded_paths if path is not None]

    if allowed and any(not _under_any_path(path, allowed) for path in changed):
        return False, "path-check-failed"
    if any(_under_any_path(path, excluded) for path in changed):
        return False, "path-check-failed"

    if task.semantic_scope:
        source = _scope_evidence_source(result.scope_assessment_source)
        evidence_present = any(
            isinstance(item, str) and item.strip()
            for item in result.scope_assessment_evidence
        )
        if result.scope_assessment != "within-scope" or not evidence_present:
            return False, "unverified"
        if source == "unsupported":
            return False, "unsupported"
        return True, source
    return True, "path-checked"


def _safe_relative_path(value: str) -> str | None:
    if not isinstance(value, str) or not value or "\\" in value:
        return None
    path = PurePosixPath(value)
    if (
        path == PurePosixPath(".")
        or path.is_absolute()
        or any(part in {"", ".", ".."} for part in path.parts)
    ):
        return None
    return path.as_posix()


def _under_any_path(path: str, roots: list[str]) -> bool:
    return any(path == root or path.startswith(root.rstrip("/") + "/") for root in roots)


def _scope_evidence_source(source: str) -> str:
    return {
        "executor-reported": "executor-reported",
        "executor": "executor-reported",
        "control-plane-observed": "control-plane-observed",
        "independently-re-run": "independently-re-run",
        "independent-review": "independent-review",
        "reference-simulation": "simulated",
    }.get(str(source).lower(), "unsupported")


def _validation_source(item: dict[str, object]) -> str:
    raw = str(item.get("evidence_origin") or item.get("observed_by") or "").lower()
    return {
        "executor": "executor-reported",
        "executor-reported": "executor-reported",
        "control-plane": "control-plane-observed",
        "control-plane-observed": "control-plane-observed",
        "independently-re-run": "independently-re-run",
        "independent-review": "independent-review",
        "reference-simulation": "simulated",
    }.get(raw, "unsupported")


def _requires_changed_files(task: TaskContract, result: ResultContract) -> bool:
    if result.status not in {"Completed", "Completed with Follow-up Required"}:
        return False
    if task.work_kind in {"implementation", "documentation", "mixed"}:
        return True
    explicit_file_scope = any(
        isinstance(item, str) and ("/" in item or item.endswith((".md", ".py", ".js", ".ts", ".tsx", ".jsx", ".json", ".toml", ".yml", ".yaml", ".sh")))
        for item in task.included_scope
    )
    return explicit_file_scope and task.work_kind not in {"inspection", "validation"}


def _validation_passed_records(item: dict[str, object]) -> bool:
    if not isinstance(item, dict):
        return False
    if _validation_source(item) == "unsupported":
        return False
    observed = item.get("observed") is True
    if not observed:
        return False
    status = str(item.get("status", "")).lower()
    result_value = str(item.get("result", "")).lower()
    exit_code = item.get("exit_code")
    if (
        status in {"failed", "fail", "error", "errored"}
        or result_value in {"failed", "fail", "error", "errored"}
        or (isinstance(exit_code, int) and not isinstance(exit_code, bool) and exit_code != 0)
    ):
        return False
    successful_states = {"pass", "passed", "success", "successful", "ok", "completed"}
    return (
        status in successful_states
        or result_value in successful_states
        or (isinstance(exit_code, int) and not isinstance(exit_code, bool) and exit_code == 0)
    )


def _validation_performed(required: set[str], result: ResultContract) -> bool:
    aliases = {
        "check": ("check", "validate", "lint", "git diff --check"),
        "test": ("test", "unittest", "pytest", "cargo test", "go test"),
        "verify": ("verify", "runtime", "browser", "smoke"),
        "review": ("review", "audit"),
        "independent-review": ("independent-review", "independent review"),
    }
    evidence = result.validation_evidence
    for capability in required:
        matched_success = False
        saw_failed_for_capability = False
        for item in evidence:
            if not isinstance(item, dict):
                continue
            command = str(item.get("command", "")).lower()
            capability_name = str(item.get("capability", "")).lower()
            tokens = aliases.get(capability, (capability,))
            command_matches = any(token in command for token in tokens)
            capability_matches = capability_name == capability.lower()
            if not (command_matches or capability_matches):
                continue
            if _validation_passed_records(item):
                matched_success = True
            else:
                saw_failed_for_capability = True
        if not matched_success or saw_failed_for_capability:
            return False
    return True


def _validation_evidence_status(required: set[str], result: ResultContract) -> str:
    aliases = {
        "check": ("check", "validate", "lint", "git diff --check"),
        "test": ("test", "unittest", "pytest", "cargo test", "go test"),
        "verify": ("verify", "runtime", "browser", "smoke"),
        "review": ("review", "audit"),
        "independent-review": ("independent-review", "independent review"),
    }
    sources: list[str] = []
    for capability in required:
        tokens = aliases.get(capability, (capability,))
        matching = [
            item
            for item in result.validation_evidence
            if isinstance(item, dict)
            and (
                str(item.get("capability", "")).lower() == capability.lower()
                or any(
                    token in str(item.get("command", "")).lower()
                    for token in tokens
                )
            )
        ]
        if not matching:
            return "unsupported"
        sources.extend(_validation_source(item) for item in matching)

    if not sources or "unsupported" in sources:
        return "unsupported"
    if "executor-reported" in sources:
        return "executor-reported"
    if "simulated" in sources:
        return "simulated"
    if "independent-review" in sources:
        return "independent-review"
    if "independently-re-run" in sources:
        return "independently-re-run"
    return "control-plane-observed"


def should_synchronize(task: TaskContract, result: ResultContract, audit: AuditFinding) -> bool:
    if audit.outcome != "PASS":
        return False
    return result.architecture_changed or result.repo_truth_materially_changed


def apply_sync(result: ResultContract) -> ResultContract:
    handoff = dict(result.aios_handoff or {})
    requested = bool(handoff.get("truth_sync_requested"))
    applied = bool(handoff.get("truth_sync_applied"))
    verified = bool(handoff.get("truth_sync_verified"))
    result.truth_synchronized = requested and applied and verified
    handoff["repository_truth_refresh_required"] = not result.truth_synchronized
    handoff["truth_sync_result"] = "verified" if result.truth_synchronized else "missing-evidence"
    result.aios_handoff = handoff
    return result


def expected_validation_depth(risk: str) -> list[str]:
    return validation_for_risk(risk)
