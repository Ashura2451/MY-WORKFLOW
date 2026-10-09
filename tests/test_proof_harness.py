"""Deterministic proof harness for the AIOS control loop."""

from __future__ import annotations

import subprocess
import tempfile
import unittest
from dataclasses import replace
from unittest.mock import patch
from pathlib import Path

from aios_control.audit import audit_result, expected_validation_depth
from aios_control.contracts import (
    HumanApproval,
    Objective,
    ResultContract,
    TruthSnapshot,
    approval_fingerprint,
)
from aios_control.executor import ReferenceExecutor, successful_result
from aios_control.loop import MAX_REMEDIATION_ATTEMPTS, fresh_truth, run_control_loop
from aios_control.policy import (
    assess_risk,
    assess_truth,
    classify,
    evaluate_gates,
    form_task_contract,
    route_capabilities,
    select_autonomy,
    validation_for_risk,
)
from aios_control.repo import observe_repository


def _low_risk_doc(task_id: str = "A") -> Objective:
    return Objective(
        id=task_id,
        statement="Update a documentation note",
        kind="documentation",
        rationale="Keep operator notes accurate",
        expected_outcome="Note updated and checked",
        included_scope=["docs/note.md"],
        excluded_scope=[".aios/architecture.md"],
        functional_acceptance_criteria=["note exists"],
        impact="low",
        blast_radius="isolated",
        uncertainty="low",
        irreversibility="reversible",
        architectural_decision_state="Decided",
        load_bearing=False,
    )


class ProofHarnessTest(unittest.TestCase):
    def test_mismatched_result_task_and_out_of_scope_env_cannot_pass(self):
        objective = Objective(
            id="exact-probe-task",
            statement="Change login refresh behavior",
            included_scope=["Change login refresh behavior"],
            excluded_paths=[".env"],
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )
        task = form_task_contract(
            objective, "implementation", "Fresh", "Low", "A3", ["develop", "check"]
        )
        result = successful_result("different-task", [".env"], ["check"])
        result.scope_assessment = "unassessed"
        result.scope_assessment_evidence = []

        finding = audit_result(task, result)

        self.assertFalse(finding.task_identity_matches)
        self.assertFalse(finding.scope_respected)
        self.assertEqual(finding.outcome, "REMEDIATE")
        self.assertNotEqual(finding.outcome, "PASS")

    def test_semantic_scope_without_evidence_is_unverified(self):
        objective = Objective(
            id="semantic-scope",
            statement="Change login refresh behavior",
            included_scope=["Change login refresh behavior"],
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )
        task = form_task_contract(
            objective, "implementation", "Fresh", "Low", "A3", ["develop", "check"]
        )
        result = successful_result("semantic-scope", ["auth/session.py"], ["check"])
        result.scope_assessment = "unassessed"
        result.scope_assessment_evidence = []

        finding = audit_result(task, result)

        self.assertFalse(finding.scope_respected)
        self.assertEqual(finding.scope_evidence_status, "unverified")
        self.assertEqual(finding.outcome, "REMEDIATE")

    def test_explicit_path_scope_is_enforced(self):
        objective = Objective(
            id="path-scope",
            statement="Update the parser",
            included_paths=["src/parser.py"],
            excluded_paths=[".env"],
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )
        task = form_task_contract(
            objective, "implementation", "Fresh", "Low", "A3", ["develop", "check"]
        )
        outside_allowed = successful_result("path-scope", ["src/other.py"], ["check"])
        excluded = successful_result("path-scope", [".env"], ["check"])

        self.assertFalse(audit_result(task, outside_allowed).scope_respected)
        self.assertFalse(audit_result(task, excluded).scope_respected)
        self.assertEqual(audit_result(task, outside_allowed).outcome, "REMEDIATE")

    def test_validation_provenance_is_reported_or_verified_without_conflation(self):
        objective = _low_risk_doc("evidence-provenance")
        task = form_task_contract(
            objective, "documentation", "Fresh", "Low", "A3", ["document", "check"]
        )

        reported = successful_result("evidence-provenance", ["docs/note.md"], ["check"])
        reported.validation_evidence[0]["evidence_origin"] = "executor-reported"
        reported.validation_evidence[0]["observed_by"] = "executor-reported"
        reported_audit = audit_result(task, reported)
        self.assertEqual(reported_audit.validation_evidence_status, "executor-reported")

        verified = successful_result("evidence-provenance", ["docs/note.md"], ["check"])
        verified.validation_evidence[0]["evidence_origin"] = "independently-re-run"
        verified.validation_evidence[0]["observed_by"] = "independently-re-run"
        verified_audit = audit_result(task, verified)
        self.assertEqual(verified_audit.validation_evidence_status, "independently-re-run")
        self.assertTrue(verified_audit.required_validation_performed)

    def test_normal_review_does_not_substitute_for_independent_review(self):
        objective = Objective(
            id="critical-review-depth",
            statement="Validate critical operation",
            kind="implementation",
            impact="critical",
            blast_radius="production",
            uncertainty="critical",
            irreversibility="critical",
            architectural_decision_state="Decided",
        )
        task = form_task_contract(
            objective,
            "implementation",
            "Fresh",
            "Critical",
            "A0",
            ["develop", "check", "test", "verify", "review", "independent-review"],
        )
        result = successful_result(
            objective.id,
            ["src/operation.py"],
            ["check", "test", "verify", "review"],
        )

        finding = audit_result(task, result)

        self.assertFalse(finding.required_validation_performed)
        self.assertFalse(finding.objective_satisfied)
        self.assertEqual(finding.outcome, "REMEDIATE")

    def test_valid_semantic_assessment_and_matching_result_remain_acceptable(self):
        objective = Objective(
            id="valid-semantic-task",
            statement="Change login refresh behavior",
            included_scope=["Change login refresh behavior"],
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )
        task = form_task_contract(
            objective, "implementation", "Fresh", "Low", "A3", ["develop", "check"]
        )
        result = successful_result(
            "valid-semantic-task", ["auth/session.py"], ["check"]
        )

        finding = audit_result(task, result)

        self.assertTrue(finding.task_identity_matches)
        self.assertTrue(finding.scope_respected)
        self.assertEqual(finding.scope_evidence_status, "simulated")
        self.assertEqual(finding.outcome, "PASS")

    def test_critical_approval_is_task_bound_and_audited(self):
        objective = Objective(
            id="critical-approved-task",
            statement="Apply approved production recovery",
            impact="critical",
            blast_radius="production",
            uncertainty="critical",
            irreversibility="critical",
            architectural_decision_state="Decided",
        )
        risk = assess_risk(objective)
        autonomy = select_autonomy(risk, objective)
        self.assertEqual(risk, "Critical")
        self.assertEqual(autonomy, "A0")
        self.assertEqual(
            evaluate_gates(objective, "Fresh", risk, autonomy, ["governance"])[0],
            "critical-approval",
        )

        objective.human_approval = HumanApproval(
            task_id=objective.id,
            objective_fingerprint=approval_fingerprint(objective),
            decision="APPROVED",
            approved_by="business-owner",
            rationale="Approved bounded recovery",
            approved_at="2026-10-05T10:00:00-04:00",
        )
        self.assertIsNone(
            evaluate_gates(objective, "Fresh", risk, autonomy, ["governance"])
        )
        valid_approval = objective.human_approval
        changed_objective = replace(objective, statement="Changed recovery objective")
        self.assertEqual(
            evaluate_gates(
                changed_objective,
                "Fresh",
                risk,
                autonomy,
                ["governance"],
            )[0],
            "critical-approval",
        )
        objective.human_approval = replace(
            objective.human_approval,
            approved_by=None,
        )
        self.assertEqual(
            evaluate_gates(objective, "Fresh", risk, autonomy, ["governance"])[0],
            "critical-approval",
        )
        objective.human_approval = valid_approval
        objective.human_approval = "approved"
        self.assertEqual(
            evaluate_gates(objective, "Fresh", risk, autonomy, ["governance"])[0],
            "critical-approval",
        )
        blocked = run_control_loop(objective, fresh_truth(), ReferenceExecutor())
        self.assertEqual(blocked.status, "BLOCKED")
        self.assertTrue(
            any(
                stage.name == "Human Approval" and stage.outcome == "malformed"
                for stage in blocked.stages
            )
        )
        objective.human_approval = valid_approval

        changed_task = replace(objective, id="different-critical-task")
        changed_risk = assess_risk(changed_task)
        self.assertEqual(
            evaluate_gates(
                changed_task,
                "Fresh",
                changed_risk,
                select_autonomy(changed_risk, changed_task),
                ["governance"],
            )[0],
            "critical-approval",
        )

        executor = ReferenceExecutor(
            [successful_result(objective.id, ["recovery.py"], ["check", "test", "verify", "review", "independent-review"])]
        )
        outcome = run_control_loop(objective, fresh_truth(), executor)
        self.assertEqual(outcome.status, "COMPLETE")
        self.assertEqual(outcome.task.human_approval.approved_by, "business-owner")
        self.assertIn(
            "business-owner",
            outcome.execution_packet.render_human(),
        )
        self.assertTrue(
            any(stage.name == "Human Approval" and stage.outcome == "APPROVED" for stage in outcome.stages)
        )

    def test_classification_uses_typed_work_kind_not_keywords(self):
        objective = Objective(
            id="typed-classification",
            statement="Validate the security architecture documentation.",
            kind="implementation",
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
        )

        self.assertEqual(classify(objective), "implementation")
        self.assertIsNone(
            evaluate_gates(objective, "Fresh", "Low", "A2", ["governance"])
        )

    def test_unknown_explicit_required_capability_blocks(self):
        objective = Objective(
            id="missing-capability",
            statement="Make a change",
            required_capability="not-registered",
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
        )

        gate = evaluate_gates(objective, "Fresh", "Low", "A2", ["governance"])

        self.assertEqual(gate[0], "capability-unavailable")

    def test_omitted_governance_factors_fail_closed(self):
        for field in ("impact", "blast_radius", "uncertainty", "irreversibility"):
            values = {
                "impact": "low",
                "blast_radius": "isolated",
                "uncertainty": "low",
                "irreversibility": "reversible",
            }
            values[field] = None
            objective = Objective(id=f"unknown-{field}", statement="Make a change", **values)
            self.assertEqual(assess_risk(objective), "High", field)
        self.assertEqual(Objective(id="unknown-state", statement="Make a change").architectural_decision_state, "Unknown")

    def test_malformed_governance_factor_is_conservative(self):
        objective = Objective(
            id="malformed",
            statement="Make a change",
            impact="not-a-factor",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
        )
        self.assertEqual(assess_risk(objective), "High")

    def test_irreversibility_and_unknown_factors_raise_risk(self):
        reversible = Objective(
            id="reversible",
            statement="Make a change",
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
        )
        irreversible = Objective(
            id="irreversible",
            statement="Make a change",
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="irreversible",
        )
        mixed_unknown = Objective(
            id="mixed-unknown",
            statement="Make a change",
            impact="low",
            blast_radius=None,
            uncertainty="low",
            irreversibility="reversible",
        )
        self.assertEqual(assess_risk(reversible), "Low")
        self.assertEqual(assess_risk(irreversible), "High")
        self.assertEqual(assess_risk(mixed_unknown), "High")

    def test_architecture_change_requires_explicit_authorization(self):
        unauthorized = form_task_contract(
            _low_risk_doc("unauthorized"), "implementation", "Fresh", "Low", "A3", ["develop", "check"]
        )
        changed = successful_result("unauthorized", ["module.py"], ["check"], architecture_changed=True)
        finding = audit_result(unauthorized, changed)
        self.assertEqual(finding.outcome, "ESCALATE")
        authorized_objective = _low_risk_doc("authorized")
        authorized_objective.architecture_authorized = True
        authorized_objective.included_scope = ["module.py"]
        authorized = form_task_contract(
            authorized_objective, "implementation", "Fresh", "Low", "A3", ["develop", "check"]
        )
        changed.task_id = "authorized"
        changed.truth_synchronized = True
        self.assertEqual(audit_result(authorized, changed).outcome, "PASS")

    def test_authorized_truth_sync_carries_instruction_and_can_recover_unknown_truth(self):
        truth = TruthSnapshot(
            commit="abc123",
            layout_signature="layout-v1",
            recorded_commit="abc123",
            recorded_layout_signature="layout-v1",
            project_truth_state="Partial",
        )
        instructions = [
            "Target: .aios/architecture.md; decision: .aios/decisions/DB-001.md; "
            "Business Owner ratified SQLite; preserve the migration evidence.",
            "Target: .aios/repo_truth.md; record observed SQLite persistence and "
            "preserve unverified deployment and migration facts.",
        ]
        unauthorized = Objective(
            id="truth-sync-no-approval",
            statement="Apply an architecture truth update",
            kind="truth-sync",
            architectural_decision="Adopt SQLite as ratified in .aios/decisions/DB-001.md",
            architectural_decision_state="Unknown",
            load_bearing=True,
            included_paths=[".aios/architecture.md", ".aios/repo_truth.md"],
            truth_sync_instructions=instructions,
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
        )
        blocked_executor = ReferenceExecutor(
            [successful_result("truth-sync-no-approval", [".aios/architecture.md"])]
        )

        blocked = run_control_loop(unauthorized, truth, blocked_executor)

        self.assertEqual(blocked.status, "BLOCKED")
        self.assertEqual(blocked.gate, "truth-sync-authorization")
        self.assertEqual(blocked_executor.started_tasks, [])

        authorized = Objective(
            id="truth-sync-approved",
            statement="Apply the ratified SQLite architecture and synchronize observed repository truth",
            kind="truth-sync",
            architectural_decision="Adopt SQLite as ratified in .aios/decisions/DB-001.md",
            architectural_decision_state="Decided",
            architecture_authorized=True,
            decision_rationale=(
                "Explicit Business Owner approval recorded in .aios/decisions/DB-001.md."
            ),
            load_bearing=True,
            included_paths=[".aios/architecture.md", ".aios/repo_truth.md"],
            truth_sync_instructions=instructions,
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
        )
        incomplete_authorization = replace(
            authorized, architectural_decision="", decision_rationale=""
        )
        self.assertEqual(
            evaluate_gates(
                incomplete_authorization, "Unknown", "Low", "A3", ["governance"]
            )[0],
            "truth-sync-authorization",
        )
        missing_target_instruction = replace(
            authorized, truth_sync_instructions=[instructions[0]]
        )
        self.assertEqual(
            evaluate_gates(
                missing_target_instruction, "Unknown", "Low", "A3", ["governance"]
            )[0],
            "truth-sync-authorization",
        )
        result = successful_result(
            authorized.id,
            [".aios/architecture.md", ".aios/repo_truth.md"],
            ["check"],
            architecture_changed=True,
        )
        result.truth_synchronized = True
        result.aios_handoff.update(
            {
                "truth_sync_requested": True,
                "truth_sync_applied": True,
                "truth_sync_verified": True,
            }
        )
        executor = ReferenceExecutor([result])

        completed = run_control_loop(authorized, truth, executor)

        self.assertEqual(
            completed.status,
            "COMPLETE",
            f"{completed.message}: {completed.audit}; {completed.stages}",
        )
        self.assertTrue(completed.synchronized)
        assert completed.execution_packet is not None
        self.assertEqual(completed.execution_packet.truth_sync_instructions, instructions)
        self.assertEqual(completed.task.truth_status, "Unknown")
        self.assertEqual(completed.execution_packet.approved_paths, authorized.included_paths)

    def test_architecture_work_kind_is_explicit_route(self):
        objective = Objective(
            id="architecture",
            statement="Replace the database engine",
            kind="architecture",
            impact="high",
            blast_radius="wide",
            uncertainty="high",
            irreversibility="irreversible",
            architectural_decision_state="Decided",
        )
        self.assertIn("architect", route_capabilities(objective, "architecture", assess_risk(objective), "Fresh"))

    def test_workflow_policy_scenarios(self):
        scenarios = {
            "Rename a local variable.": ("Low", "implementation"),
            "Change the color and spacing of an existing settings page.": ("Low", "implementation"),
            "Add authentication with persistent session storage.": ("High", "implementation"),
            "Replace the database engine.": ("High", "architecture"),
            "Modify production payment behavior.": ("Critical", "implementation"),
            "Update a README typo.": ("Low", "documentation"),
        }
        for statement, expected in scenarios.items():
            objective = Objective(
                id=statement[:8], statement=statement, kind="architecture" if expected[1] == "architecture" else expected[1],
                impact="critical" if "production payment" in statement else "low",
                blast_radius="production" if "production payment" in statement else "isolated",
                uncertainty="high" if "authentication" in statement or "database" in statement else "low",
                irreversibility="irreversible" if "database" in statement else "reversible",
                architectural_decision_state="Decided",
            )
            self.assertEqual(assess_risk(objective), expected[0], statement)
            self.assertEqual(classify(objective), expected[1], statement)

    def test_stale_truth_policy_scenario_blocks_implementation(self):
        outcome = run_control_loop(
            _low_risk_doc("stale"),
            TruthSnapshot("new", "changed", "old", "original"),
            ReferenceExecutor([]),
        )
        self.assertEqual(outcome.gate, "stale-truth")

    def test_control_loop_records_decision_rationale(self):
        objective = _low_risk_doc("rationale")
        outcome = run_control_loop(
            objective,
            fresh_truth(),
            ReferenceExecutor([successful_result("rationale", ["docs/note.md"], ["check"])]),
        )
        evidence = {stage.name: stage.evidence for stage in outcome.stages}
        self.assertIn("highest factor rank", evidence["Risk"])
        self.assertIn("explicit low-risk evidence", evidence["Autonomy"])
        self.assertIn("selected from", evidence["Routing"])

    def test_scenario_a_normal_low_risk_pass(self):
        objective = _low_risk_doc("A")
        executor = ReferenceExecutor(
            [
                successful_result(
                    "A",
                    files_changed=["docs/note.md"],
                    validation_commands=["check: scripts/validate_aios_v2.sh"],
                )
            ]
        )
        outcome = run_control_loop(objective, fresh_truth(), executor)
        self.assertEqual(outcome.status, "COMPLETE")
        self.assertEqual(outcome.audit_outcome, "PASS")
        self.assertEqual(outcome.attempts, 1)
        self.assertIsNotNone(outcome.task)
        self.assertEqual(outcome.task.risk, "Low")
        self.assertIn(outcome.task.autonomy_level, {"A2", "A3"})
        self.assertEqual(outcome.task.validation_requirements, ["check"])
        self.assertTrue(any(stage.name == "Synchronization" for stage in outcome.stages))
        self.assertEqual(len(executor.started_tasks), 1)

    def test_scenario_b_architecture_decision_required(self):
        objective = Objective(
            id="B",
            statement="Introduce a new persistence boundary",
            kind="implementation",
            load_bearing=True,
            architectural_decision_state="Unknown",
            impact="high",
            blast_radius="wide",
            uncertainty="high",
            irreversibility="reversible",
            included_scope=["aios_control/store.py"],
        )
        executor = ReferenceExecutor(
            [successful_result("B", ["aios_control/store.py"], ["check", "test", "verify", "review"])]
        )
        outcome = run_control_loop(objective, fresh_truth(), executor)
        self.assertEqual(outcome.status, "BLOCKED")
        self.assertEqual(outcome.gate, "architecture-required")
        self.assertIn("ROUTE TO ARCHITECTURE", outcome.message)
        self.assertEqual(executor.started_tasks, [])
        self.assertIsNotNone(outcome.task)
        self.assertIn("architect", outcome.task.required_capabilities)

    def test_scenario_c_validation_failure_remediates(self):
        objective = _low_risk_doc("C")
        executor = ReferenceExecutor(
            [
                successful_result(
                    "C",
                    files_changed=["docs/note.md"],
                    validation_commands=["check: scripts/validate_aios_v2.sh"],
                    validation_passed=False,
                    failures=["check failed"],
                ),
                successful_result(
                    "C",
                    files_changed=["docs/note.md"],
                    validation_commands=["check: scripts/validate_aios_v2.sh"],
                ),
            ]
        )
        outcome = run_control_loop(objective, fresh_truth(), executor)
        self.assertEqual(outcome.status, "COMPLETE")
        self.assertEqual(outcome.audit_outcome, "PASS")
        self.assertEqual(outcome.attempts, 2)
        remediations = [stage for stage in outcome.stages if stage.name == "Remediation"]
        self.assertEqual(len(remediations), 1)
        self.assertEqual(len(executor.started_tasks), 2)

    def test_scenario_d_repeated_remediation_escalates_at_three(self):
        self.assertEqual(MAX_REMEDIATION_ATTEMPTS, 3)
        objective = _low_risk_doc("D")
        failed = successful_result(
            "D",
            files_changed=["docs/note.md"],
            validation_commands=["check: scripts/validate_aios_v2.sh"],
            validation_passed=False,
            failures=["check failed"],
        )
        executor = ReferenceExecutor([failed, failed, failed, failed])
        outcome = run_control_loop(objective, fresh_truth(), executor)
        self.assertEqual(outcome.status, "ESCALATED")
        self.assertEqual(outcome.audit_outcome, "ESCALATE")
        self.assertEqual(outcome.attempts, 3)
        self.assertEqual(len(executor.started_tasks), 3)
        self.assertIn("budget exhausted", outcome.message)
        self.assertTrue(any(stage.name == "Escalation" for stage in outcome.stages))

    def test_scenario_e_stale_repository_truth(self):
        objective = _low_risk_doc("E")
        truth = TruthSnapshot(
            commit="observed-2",
            layout_signature="layout-changed",
            recorded_commit="recorded-1",
            recorded_layout_signature="layout-original",
        )
        executor = ReferenceExecutor(
            [successful_result("E", ["docs/note.md"], ["check: scripts/validate_aios_v2.sh"])]
        )
        outcome = run_control_loop(objective, truth, executor)
        self.assertEqual(outcome.status, "BLOCKED")
        self.assertEqual(outcome.gate, "stale-truth")
        self.assertIn("refresh", outcome.message.lower())
        self.assertEqual(executor.started_tasks, [])
        self.assertTrue(any(stage.outcome == "Stale" for stage in outcome.stages))

    def test_scenario_f_architectural_drift(self):
        objective = Objective(
            id="F",
            statement="Adjust documentation only",
            kind="documentation",
            included_scope=["docs/note.md"],
            excluded_scope=[".aios/architecture.md", "Unrelated architectural redesign"],
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )
        executor = ReferenceExecutor(
            [
                successful_result(
                    "F",
                    files_changed=["docs/note.md", ".aios/architecture.md"],
                    validation_commands=["check: scripts/validate_aios_v2.sh"],
                    architecture_changed=True,
                    drift="Control plane ownership moved into a fourth truth file",
                    extra_files=[],
                )
            ]
        )
        outcome = run_control_loop(objective, fresh_truth(), executor)
        self.assertEqual(outcome.status, "ESCALATED")
        self.assertEqual(outcome.audit_outcome, "ESCALATE")
        self.assertIsNotNone(outcome.audit)
        self.assertNotEqual(outcome.audit.architectural_drift, "NONE")
        self.assertFalse(outcome.audit.architecture_respected)
        self.assertEqual(len(executor.started_tasks), 1)

    def test_scenario_g_risk_based_validation_depth(self):
        low = _low_risk_doc("G-low")
        high = Objective(
            id="G-high",
            statement="Change authorization checks",
            kind="implementation",
            impact="high",
            blast_radius="wide",
            uncertainty="medium",
            irreversibility="reversible",
            architectural_decision_state="Decided",
            load_bearing=False,
            included_scope=["auth.py"],
        )
        low_risk = assess_risk(low)
        high_risk = assess_risk(high)
        self.assertEqual(low_risk, "Low")
        self.assertEqual(high_risk, "High")
        low_validation = validation_for_risk(low_risk)
        high_validation = validation_for_risk(high_risk)
        self.assertEqual(low_validation, ["check"])
        self.assertIn("check", high_validation)
        self.assertIn("test", high_validation)
        self.assertIn("review", high_validation)
        self.assertGreater(len(high_validation), len(low_validation))
        self.assertEqual(expected_validation_depth(low_risk), low_validation)
        low_caps = route_capabilities(low, "documentation", low_risk, "Fresh")
        high_caps = route_capabilities(high, "implementation", high_risk, "Fresh")
        self.assertIn("document", low_caps)
        self.assertNotIn("review", low_caps)
        self.assertIn("develop", high_caps)
        self.assertIn("review", high_caps)

        high_executor = ReferenceExecutor(
            [
                successful_result(
                    "G-high",
                    files_changed=["auth.py"],
                    validation_commands=["check", "test", "verify", "review"],
                )
            ]
        )
        high_outcome = run_control_loop(high, fresh_truth(), high_executor)
        self.assertEqual(high_outcome.status, "COMPLETE")
        self.assertGreater(
            len(high_outcome.task.validation_requirements),
            len(run_control_loop(
                low,
                fresh_truth(),
                ReferenceExecutor(
                    [
                        successful_result(
                            "G-low",
                            ["docs/note.md"],
                            ["check: scripts/validate_aios_v2.sh"],
                        )
                    ]
                ),
            ).task.validation_requirements),
        )

    def test_completed_implementation_with_empty_required_result_fields_remediates(self):
        objective = Objective(
            id="empty-result",
            statement="Update implementation",
            kind="implementation",
            included_scope=["src.py"],
            functional_acceptance_criteria=["behavior updated"],
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )
        result = ResultContract(
            task_id="empty-result",
            status="Completed",
            summary="No-op claimed complete",
            actual_scope=[],
            files_changed=[],
            architecture_impact="none",
            runtime_impact="none",
            validation_evidence=[],
            failures=[],
            risks=[],
            unknowns=[],
            technical_debt_created="None",
            technical_debt_removed="None",
            architectural_drift="NONE",
            decisions_required=[],
            recommendation="Accept",
            aios_handoff={},
        )

        outcome = run_control_loop(objective, fresh_truth(), ReferenceExecutor([result]), max_remediation=1)

        self.assertEqual(outcome.status, "ESCALATED")
        self.assertEqual(outcome.audit_outcome, "ESCALATE")
        self.assertIn("incomplete Result Contract", "; ".join(outcome.audit.reasons))

    def test_completed_implementation_without_files_changed_remediates(self):
        objective = Objective(
            id="no-files",
            statement="Change implementation behavior",
            kind="implementation",
            included_scope=["src.py"],
            functional_acceptance_criteria=["behavior updated"],
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )
        result = successful_result("no-files", ["src.py"], ["check"])
        result.actual_scope = ["Implemented behavior update"]
        result.files_changed = []

        outcome = run_control_loop(objective, fresh_truth(), ReferenceExecutor([result]), max_remediation=1)

        self.assertEqual(outcome.status, "ESCALATED")
        self.assertEqual(outcome.audit_outcome, "ESCALATE")
        self.assertIn("files_changed", "; ".join(outcome.audit.reasons))

    def test_legitimate_no_code_inspection_result_can_pass_without_files_changed(self):
        objective = Objective(
            id="inspect-only",
            statement="Inspect repository state",
            kind="inspection",
            included_scope=["repository inspection"],
            functional_acceptance_criteria=["inspection completed"],
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )
        result = successful_result("inspect-only", ["evidence.md"], ["check"])
        result.actual_scope = ["Inspected repository state; no repository changes required"]
        result.files_changed = []
        result.aios_handoff["next_action"] = "No changes required"

        outcome = run_control_loop(objective, fresh_truth(), ReferenceExecutor([result]))

        self.assertEqual(outcome.status, "COMPLETE")
        self.assertEqual(outcome.audit_outcome, "PASS")

    def test_missing_validation_evidence_or_handoff_remediates(self):
        objective = _low_risk_doc("missing-evidence")
        no_evidence = successful_result("missing-evidence", ["docs/note.md"], ["check"])
        no_evidence.validation_evidence = []

        evidence_outcome = run_control_loop(objective, fresh_truth(), ReferenceExecutor([no_evidence]), max_remediation=1)

        self.assertEqual(evidence_outcome.status, "ESCALATED")
        self.assertEqual(evidence_outcome.audit_outcome, "ESCALATE")
        self.assertIn("validation_evidence", "; ".join(evidence_outcome.audit.reasons))

        no_handoff = successful_result("missing-evidence", ["docs/note.md"], ["check"])
        no_handoff.aios_handoff = {}

        handoff_outcome = run_control_loop(objective, fresh_truth(), ReferenceExecutor([no_handoff]), max_remediation=1)

        self.assertEqual(handoff_outcome.status, "ESCALATED")
        self.assertEqual(handoff_outcome.audit_outcome, "ESCALATE")
        self.assertIn("aios_handoff", "; ".join(handoff_outcome.audit.reasons))

    def test_truth_semantics_pure_sync_is_fresh(self):
        from aios_control.policy import assess_truth

        snapshot = TruthSnapshot(
            commit="new",
            layout_signature="same",
            recorded_commit="old",
            recorded_layout_signature="same",
            is_pure_sync=True,
        )
        self.assertEqual(assess_truth(snapshot), "Fresh")

    def test_truth_semantics_reality_change_is_slightly_stale(self):
        from aios_control.policy import assess_truth

        snapshot = TruthSnapshot(
            commit="new",
            layout_signature="same",
            recorded_commit="old",
            recorded_layout_signature="same",
            is_pure_sync=False,
        )
        self.assertEqual(assess_truth(snapshot), "Slightly Stale")

    def test_truth_semantics_layout_mismatch_is_stale(self):
        from aios_control.policy import assess_truth

        snapshot = TruthSnapshot(
            commit="new",
            layout_signature="new-layout",
            recorded_commit="old",
            recorded_layout_signature="old-layout",
            is_pure_sync=False,
        )
        self.assertEqual(assess_truth(snapshot), "Stale")

    def test_truth_semantics_missing_artifacts_is_unknown(self):
        from aios_control.policy import assess_truth

        snapshot = TruthSnapshot(
            commit="new",
            layout_signature="same",
            recorded_commit="old",
            recorded_layout_signature="same",
            vision_present=False,
        )
        self.assertEqual(assess_truth(snapshot), "Unknown")

    def test_truth_semantics_uninitialized_project_truth_is_not_fresh(self):
        from aios_control.policy import assess_truth

        snapshot = TruthSnapshot(
            commit="same",
            layout_signature="same-layout",
            recorded_commit="same",
            recorded_layout_signature="same-layout",
            project_truth_state="Uninitialized",
        )
        self.assertEqual(assess_truth(snapshot), "Unknown")

    def test_uninitialized_project_truth_blocks_executor_start(self):
        class RecordingExecutor(ReferenceExecutor):
            def start(self, task):
                self.started = True
                return super().start(task)

        objective = _low_risk_doc("uninitialized-truth")
        executor = RecordingExecutor()
        executor.started = False
        truth = TruthSnapshot(
            commit="same",
            layout_signature="same-layout",
            recorded_commit="same",
            recorded_layout_signature="same-layout",
            project_truth_state="Uninitialized",
        )

        outcome = run_control_loop(objective, truth, executor)

        self.assertEqual(outcome.status, "BLOCKED")
        self.assertEqual(outcome.gate, "stale-truth")
        self.assertFalse(executor.started)
        self.assertIn("project truth is Uninitialized", outcome.stages[1].evidence)

    def test_slightly_stale_truth_does_not_block_low_risk(self):
        objective = _low_risk_doc("fresh-enough")
        truth = TruthSnapshot(
            commit="new",
            layout_signature="same-layout",
            recorded_commit="old",
            recorded_layout_signature="same-layout",
        )
        executor = ReferenceExecutor(
            [
                successful_result(
                    "fresh-enough",
                    ["docs/note.md"],
                    ["check: scripts/validate_aios_v2.sh"],
                )
            ]
        )
        outcome = run_control_loop(objective, truth, executor)
        self.assertEqual(outcome.status, "COMPLETE")
        self.assertTrue(any(stage.outcome == "Slightly Stale" for stage in outcome.stages))

    def test_reference_adapter_cancel(self):
        from aios_control.capabilities import ExecutionPacket

        packet = ExecutionPacket(
            task_id="Z",
            objective="Update a documentation note",
            selected_capabilities=["document", "check"],
        )
        executor = ReferenceExecutor([successful_result("Z", ["docs/note.md"], ["check"])])
        handle = executor.start(packet)
        self.assertEqual(executor.status(handle), "started")
        executor.cancel(handle)
        self.assertEqual(executor.status(handle), "cancelled")

    def test_reference_adapter_rejects_internal_task_contract(self):
        from aios_control.policy import form_task_contract

        objective = _low_risk_doc("internal-only")
        task = form_task_contract(objective, "documentation", "Fresh", "Low", "A3", ["document", "check"])

        with self.assertRaisesRegex(TypeError, "ExecutionPacket only"):
            ReferenceExecutor().start(task)

    def test_executor_exception_is_contained_and_records_failed_result(self):
        class ExplodingExecutor:
            name = "exploding"

            def start(self, task):
                raise RuntimeError("executor crashed")

            def status(self, handle):
                return "failed"

            def result(self, handle):
                raise RuntimeError("executor crashed")

            def cancel(self, handle):
                pass

        objective = _low_risk_doc("explode")
        outcome = run_control_loop(objective, fresh_truth(), ExplodingExecutor())
        self.assertIsNotNone(outcome.result)
        self.assertEqual(outcome.result.status, "Failed")
        self.assertFalse(outcome.result.validation_passed)
        self.assertIn("Executor", outcome.result.summary)
        self.assertNotIn("executor crashed", outcome.result.summary.lower())
        self.assertIsNotNone(outcome.audit)
        self.assertIn(outcome.audit.outcome, {"REMEDIATE", "ESCALATE"})

    def test_validation_evidence_requires_observed_success(self):
        objective = Objective(
            id="validate",
            statement="Change access control logic",
            kind="implementation",
            impact="high",
            blast_radius="wide",
            uncertainty="medium",
            irreversibility="reversible",
            architectural_decision_state="Decided",
            included_scope=["auth.py"],
        )
        result = successful_result("validate", ["auth.py"], ["check", "test"])
        # With failed validation but proper observed_by field, should reject
        result.validation_evidence = [
            {"command": "./scripts/check.sh", "status": "passed", "observed": True, "observed_by": "reference-simulation", "capability": "check"},
            {"command": "pytest -q", "status": "failed", "observed": True, "observed_by": "reference-simulation", "capability": "test"},
        ]
        result.validation_passed = False
        result.failures = ["test validation failed"]
        task = form_task_contract(objective, "implementation", "Fresh", "Medium", "A2", ["develop", "check", "test"])
        finding = audit_result(task, result)
        self.assertFalse(finding.required_validation_performed)
        self.assertEqual(finding.outcome, "REMEDIATE")

        # With all passed validation and proper provenance, should accept
        result.validation_evidence = [
            {"command": "./scripts/check.sh", "status": "passed", "observed": True, "observed_by": "reference-simulation", "capability": "check"},
            {"command": "pytest -q", "status": "passed", "observed": True, "observed_by": "reference-simulation", "capability": "test"},
        ]
        result.validation_passed = True
        result.failures = []
        task = form_task_contract(objective, "implementation", "Fresh", "Medium", "A2", ["develop", "check", "test"])
        self.assertTrue(audit_result(task, result).required_validation_performed)

    def test_truth_sync_requires_verified_evidence(self):
        result = successful_result("sync", [".aios/repo_truth.md"], ["check"], architecture_changed=False)
        result.repo_truth_materially_changed = True
        result.aios_handoff = {
            "truth_sync_requested": True,
            "truth_sync_applied": True,
            "truth_sync_verified": False,
            "repository_truth_refresh_required": True,
        }
        self.assertFalse(apply_sync(result).truth_synchronized)
        result.aios_handoff["truth_sync_verified"] = True
        self.assertTrue(apply_sync(result).truth_synchronized)

    def test_sync_stage_state_agrees_with_truth_synchronized(self):
        """Synchronization stage must only report success when truth_synchronized is true."""
        from aios_control.policy import form_task_contract
        from aios_control.audit import AuditFinding, apply_sync, should_synchronize

        # When sync is not required, the stage records that explicitly.
        objective = _low_risk_doc("no-sync")
        task = form_task_contract(objective, "documentation", "Fresh", "Low", "A3", ["document", "check"])
        executor = ReferenceExecutor([successful_result("no-sync", ["docs/note.md"])])
        outcome = run_control_loop(objective, fresh_truth(), executor)
        sync_stage = next((s for s in outcome.stages if s.name == "Synchronization"), None)
        self.assertIsNotNone(sync_stage)
        self.assertEqual(sync_stage.outcome, "not-required")
        self.assertFalse(outcome.synchronized)
        self.assertEqual(outcome.status, "COMPLETE")

        # Synchronization requires all three handoff evidence fields.
        result = successful_result("test", [".aios/repo_truth.md"], ["check"])
        result.truth_synchronized = True  # Initially true
        result.repo_truth_materially_changed = True
        result.aios_handoff = {
            "truth_sync_requested": True,
            "truth_sync_applied": True,
            "truth_sync_verified": False,
        }

        self.assertTrue(result.truth_synchronized)
        apply_sync(result)
        self.assertFalse(result.truth_synchronized,
            "apply_sync must clear truth_synchronized when verification fails")

        # Force the control path past audit so this test isolates the loop's
        # post-apply check rather than validation setup.
        result_impl = successful_result("impl", [".aios/repo_truth.md"], ["check"])
        result_impl.truth_synchronized = True
        result_impl.repo_truth_materially_changed = True
        result_impl.aios_handoff = {
            "truth_sync_requested": True,
            "truth_sync_applied": True,
            "truth_sync_verified": False,
        }
        objective_impl = _low_risk_doc("impl")
        task_impl = form_task_contract(objective_impl, "documentation", "Fresh", "Low", "A3", ["document", "check"])
        executor_impl = ReferenceExecutor([result_impl])
        with patch("aios_control.loop.audit_result", return_value=AuditFinding(
            objective_satisfied=True,
            scope_respected=True,
            architecture_respected=True,
            repository_truth_accurate=True,
            canonical_ownership_preserved=True,
            unnecessary_complexity=False,
            acceptance_criteria_satisfied=True,
            required_validation_performed=True,
            security_or_regression_concern=False,
            technical_debt_impact="None",
            architectural_drift="NONE",
            safe_continuation=True,
            outcome="PASS",
            reasons=["audit passed"],
        )):
            outcome_impl = run_control_loop(objective_impl, fresh_truth(), executor_impl)

        self.assertEqual(outcome_impl.status, "ESCALATED")
        self.assertFalse(outcome_impl.synchronized)
        sync_stage_impl = next((s for s in outcome_impl.stages if s.name == "Synchronization"), None)
        self.assertIsNotNone(sync_stage_impl)
        self.assertEqual(sync_stage_impl.outcome, "failed")
        self.assertFalse(outcome_impl.result.truth_synchronized)

    def test_validation_evidence_requires_observed_by_provenance(self):
        """Validation evidence must include observed_by to distinguish executor claims from verified execution."""
        from aios_control.policy import form_task_contract

        objective = Objective(
            id="prov-test",
            statement="Test evidence provenance",
            kind="implementation",
            impact="medium",
            blast_radius="wide",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
            included_scope=["src.py"],
        )
        task = form_task_contract(objective, "implementation", "Fresh", "Medium", "A2", ["develop", "check", "test"])

        # Case 1: Evidence without observed_by should be rejected
        result_no_prov = successful_result("prov-test", ["src.py"], ["check", "test"])
        # Remove observed_by to simulate missing provenance
        for evidence in result_no_prov.validation_evidence:
            if "observed_by" in evidence:
                del evidence["observed_by"]
            evidence.pop("evidence_origin", None)

        finding = audit_result(task, result_no_prov)
        self.assertFalse(finding.required_validation_performed)
        self.assertEqual(finding.outcome, "REMEDIATE")

        result_unverified = successful_result("prov-test", ["src.py"], ["check", "test"])
        for evidence in result_unverified.validation_evidence:
            evidence["observed"] = "false"
            evidence.pop("status", None)
            evidence.pop("result", None)
            evidence.pop("exit_code", None)
        finding_unverified = audit_result(task, result_unverified)
        self.assertFalse(finding_unverified.required_validation_performed)
        self.assertEqual(finding_unverified.outcome, "REMEDIATE")

        # Case 2: Evidence with valid observed_by should be accepted
        result_with_prov = successful_result("prov-test", ["src.py"], ["check", "test"])
        for evidence in result_with_prov.validation_evidence:
            evidence["observed_by"] = "reference-simulation"

        finding2 = audit_result(task, result_with_prov)
        self.assertTrue(finding2.required_validation_performed)

    def test_executor_assertion_without_provenance_fails_validation(self):
        """Executor-supplied observed=true without observed_by provenance field must not count as evidence."""
        result = successful_result("no-prov", ["test.py"], ["test"])
        # Simulate an executor just setting observed=true without proper provenance tracking
        result.validation_evidence = [
            {
                "command": "pytest test.py",
                "status": "passed",
                "observed": True,
                # Missing "observed_by" field - this is the problem
                "capability": "test",
                "exit_code": 0,
            }
        ]
        result.validation_passed = True
        result.failures = []

        from aios_control.policy import form_task_contract
        objective = Objective(
            id="no-prov",
            statement="Test missing provenance",
            kind="implementation",
            impact="low",
            blast_radius="narrow",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
            included_scope=["test.py"],
        )
        task = form_task_contract(objective, "implementation", "Fresh", "Low", "A3", ["develop", "test"])

        finding = audit_result(task, result)
        # Without observed_by, the test evidence should be rejected
        self.assertFalse(finding.required_validation_performed)
        self.assertEqual(finding.outcome, "REMEDIATE")


from aios_control.audit import apply_sync


class WorkingTreeTruthTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.repo = Path(self.temp_dir.name)
        subprocess.run(["git", "init"], cwd=self.repo, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.name", "Test"], cwd=self.repo, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.email", "test@test.com"], cwd=self.repo, check=True, capture_output=True)

        (self.repo / ".aios").mkdir()
        (self.repo / ".aios" / "evidence").mkdir()
        (self.repo / ".aios" / "state").mkdir()
        (self.repo / ".aios" / "vision.md").write_text("vision\n", encoding="utf-8")
        (self.repo / ".aios" / "architecture.md").write_text("arch\n", encoding="utf-8")
        (self.repo / ".aios" / "repo_truth.md").write_text("truth\n", encoding="utf-8")
        (self.repo / "reality.py").write_text("reality\n", encoding="utf-8")
        (self.repo / "SYSTEM_CHANGELOG.md").write_text("changelog\n", encoding="utf-8")

        subprocess.run(["git", "add", "."], cwd=self.repo, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "init"], cwd=self.repo, check=True, capture_output=True)

    def tearDown(self):
        self.temp_dir.cleanup()

    def _setup_baseline(self):
        baseline_commit = self._git(["rev-parse", "--short", "HEAD"])
        snapshot = observe_repository(self.repo)
        truth_content = (
            "- Repository: ORCHESTRA-test\n"
            f"- Commit: `{baseline_commit}`\n"
            f"- Layout signature: `{snapshot.layout_signature}`\n"
        )
        (self.repo / ".aios" / "repo_truth.md").write_text(
            truth_content,
            encoding="utf-8",
        )
        subprocess.run(["git", "add", ".aios/repo_truth.md"], cwd=self.repo, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "sync truth"], cwd=self.repo, check=True, capture_output=True)

    def _git(self, args: list[str]) -> str:
        completed = subprocess.run(
            ["git", *args],
            cwd=self.repo,
            check=True,
            capture_output=True,
            text=True,
        )
        return completed.stdout.strip()

    def test_state_a_clean_baseline(self):
        self._setup_baseline()
        snapshot = observe_repository(self.repo)
        self.assertEqual(assess_truth(snapshot), "Fresh")

    def test_state_b_uncommitted_reality_change(self):
        self._setup_baseline()
        (self.repo / "reality.py").write_text("modified\n", encoding="utf-8")
        snapshot = observe_repository(self.repo)
        self.assertTrue(snapshot.has_uncommitted_reality_changes)
        self.assertEqual(assess_truth(snapshot), "Slightly Stale")

    def test_state_c_uncommitted_sync_change(self):
        self._setup_baseline()
        (self.repo / "SYSTEM_CHANGELOG.md").write_text("updated log\n", encoding="utf-8")
        snapshot = observe_repository(self.repo)
        self.assertTrue(snapshot.has_uncommitted_sync_changes)
        self.assertFalse(snapshot.has_uncommitted_reality_changes)
        self.assertEqual(assess_truth(snapshot), "Slightly Stale")

    def test_state_c2_staged_reality_change(self):
        self._setup_baseline()
        (self.repo / "reality.py").write_text("modified\n", encoding="utf-8")
        subprocess.run(["git", "add", "reality.py"], cwd=self.repo, check=True, capture_output=True)
        snapshot = observe_repository(self.repo)
        self.assertTrue(snapshot.has_uncommitted_reality_changes)
        self.assertEqual(assess_truth(snapshot), "Slightly Stale")

    def test_state_d_committed_sync_reconciliation(self):
        self._setup_baseline()
        (self.repo / "SYSTEM_CHANGELOG.md").write_text("another update\n", encoding="utf-8")
        subprocess.run(["git", "add", "SYSTEM_CHANGELOG.md"], cwd=self.repo, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "another sync"], cwd=self.repo, check=True, capture_output=True)
        snapshot = observe_repository(self.repo)
        self.assertEqual(assess_truth(snapshot), "Fresh")

    def test_state_e_committed_reality_change(self):
        self._setup_baseline()
        (self.repo / "reality.py").write_text("modified\n", encoding="utf-8")
        subprocess.run(["git", "add", "reality.py"], cwd=self.repo, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "modify reality"], cwd=self.repo, check=True, capture_output=True)
        snapshot = observe_repository(self.repo)
        self.assertEqual(assess_truth(snapshot), "Slightly Stale")

    def test_state_f_structural_change(self):
        self._setup_baseline()
        (self.repo / "new_file.py").write_text("new\n", encoding="utf-8")
        snapshot = observe_repository(self.repo)
        self.assertTrue(snapshot.has_uncommitted_structural_changes)
        self.assertEqual(assess_truth(snapshot), "Stale")

    def test_state_f2_deleted_file_structural_change(self):
        self._setup_baseline()
        (self.repo / "reality.py").unlink()
        snapshot = observe_repository(self.repo)
        self.assertTrue(snapshot.has_uncommitted_structural_changes)
        self.assertEqual(assess_truth(snapshot), "Stale")

    def test_state_g_missing_truth(self):
        self._setup_baseline()
        (self.repo / ".aios" / "repo_truth.md").unlink()
        snapshot = observe_repository(self.repo)
        self.assertEqual(assess_truth(snapshot), "Unknown")


if __name__ == "__main__":
    unittest.main()
