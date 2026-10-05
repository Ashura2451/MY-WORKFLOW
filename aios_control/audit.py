"""AIOS audit and materiality-based truth synchronization."""

from __future__ import annotations

from .contracts import AuditFinding, ResultContract, TaskContract
from .policy import validation_for_risk


def audit_result(task: TaskContract, result: ResultContract) -> AuditFinding:
    reasons: list[str] = []
    missing = result.missing_fields(require_files_changed=_requires_changed_files(task, result))
    if missing:
        reasons.append(f"incomplete Result Contract: {', '.join(missing)}")

    scope_respected = _scope_respected(task, result)
    if not scope_respected:
        reasons.append("actual scope exceeded Task Contract")

    required = set(task.validation_requirements)
    performed = {
        item.get("command", "")
        for item in result.validation_evidence
        if isinstance(item, dict)
    }
    # Commands may be capability names or script paths; require each
    # validation capability to appear in evidence either as itself or mapped.
    validation_performed = _validation_performed(required, result)
    if not validation_performed:
        reasons.append("required validation not performed")

    validation_ok = result.validation_passed and not result.failures
    if not validation_ok:
        reasons.append("validation failed")

    drift = result.architectural_drift not in {"", "NONE", "none", "None"}
    architecture_respected = not drift and not (
        result.architecture_changed and "Unrelated architectural redesign" in task.excluded_scope
    )
    if result.architecture_changed and not _architecture_change_authorized(task):
        architecture_respected = False
        reasons.append("architecture changed beyond Task Contract")
    if drift:
        reasons.append("architectural drift reported")

    objective_satisfied = (
        result.status in {"Completed", "Completed with Follow-up Required"}
        and validation_ok
        and not drift
        and scope_respected
        and not missing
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

    if drift and result.architecture_changed:
        outcome = "ESCALATE"
        reasons.append("material architectural drift requires architect")
    elif not architecture_respected or not ownership_preserved:
        outcome = "ESCALATE"
    elif not validation_ok or not validation_performed or not scope_respected:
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
    )


def _architecture_change_authorized(task: TaskContract) -> bool:
    return task.architecture_authorized or (
        task.work_kind == "architecture"
        and task.architectural_decision_state == "Decided"
    )


def _scope_respected(task: TaskContract, result: ResultContract) -> bool:
    allowed = set(task.included_scope)
    if not allowed:
        return True
    changed = set(result.files_changed)
    # If included_scope lists objectives rather than files, allow file changes
    # unless they collide with explicit exclusions.
    file_like = {item for item in allowed if "/" in item or item.endswith(".md")}
    if file_like and not changed.issubset(file_like):
        extra = changed - file_like
        if extra:
            return False
    excluded = set(task.excluded_scope)
    return changed.isdisjoint(excluded)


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
    # Provenance check: evidence must indicate where it came from
    observed_by = str(item.get("observed_by", "")).lower()
    if not observed_by:
        # Missing provenance: reject self-attested evidence
        return False
    # Only accept evidence from known sources
    trusted_sources = {"reference-simulation", "control-plane", "executor"}
    if observed_by not in trusted_sources:
        return False
    # Observation flag must be set AND provenance must be established
    observed = bool(item.get("observed"))
    if not observed:
        return False
    status = str(item.get("status", "")).lower()
    if status in {"failed", "fail", "error", "errored"}:
        return False
    result_value = str(item.get("result", "")).lower()
    if result_value in {"failed", "fail", "error", "errored"}:
        return False
    return True


def _validation_performed(required: set[str], result: ResultContract) -> bool:
    aliases = {
        "check": ("check", "validate", "lint", "git diff --check"),
        "test": ("test", "unittest", "pytest", "cargo test", "go test"),
        "verify": ("verify", "runtime", "browser", "smoke"),
        "review": ("review", "audit"),
        "independent-review": ("independent-review", "review"),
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
