import json
import unittest
from pathlib import Path
from unittest.mock import patch

from aios_control.capabilities import (
    CANONICAL_CAPABILITIES,
    Capability,
    CapabilityStatus,
    EvidencePacket,
    ExecutionPacket,
    ResultPacket,
    available_capabilities,
    build_execution_packet,
    build_result_packet,
    canonical_capability,
    resolve_capability,
)
from aios_control.contracts import Objective
from aios_control.context import canonical_context_files
from aios_control.executor import ReferenceExecutor, successful_result
from aios_control.loop import fresh_truth, run_control_loop
from aios_control.policy import form_task_contract, route_capabilities


class CapabilityPacketModelTest(unittest.TestCase):
    def test_canonical_capability_resolves(self):
        capability = resolve_capability("design")
        self.assertIsInstance(capability, Capability)
        self.assertEqual(capability.name, "design")
        self.assertIn("design", capability.identifier)

    def test_capability_ownership_is_explicit(self):
        self.assertEqual(resolve_capability("scope").actor, "planner")
        self.assertEqual(resolve_capability("architect").actor, "planner")
        self.assertEqual(resolve_capability("audit").actor, "planner")
        self.assertEqual(resolve_capability("develop").actor, "executor")
        self.assertEqual(resolve_capability("design").actor, "shared")

    def test_capability_rejects_ambiguous_actor_metadata(self):
        with self.assertRaises(ValueError):
            Capability("bad", "Bad", "bad", actor="anyone")

    def test_planner_selects_canonical_capability_reference(self):
        capability = resolve_capability("design")
        self.assertEqual(capability.name, "design")
        self.assertIn("skills/design/SKILL.md", capability.context_paths)

    def test_executor_receives_full_local_capability_reference(self):
        capability = resolve_capability("develop")
        self.assertIn("skills/develop/SKILL.md", capability.context_paths)
        packet = ExecutionPacket(selected_capabilities=["develop"])
        self.assertIn(".orchestra/skills/develop/SKILL.md", packet.capability_instructions[0])

    def test_capability_context_paths_resolve_to_canonical_source_files(self):
        source_files = canonical_context_files()
        for capability in CANONICAL_CAPABILITIES.values():
            self.assertTrue(capability.context_paths, capability.name)
            for path in capability.context_paths:
                self.assertIn(path, source_files, f"{capability.name}: {path}")

    def test_unavailable_capability_is_detected(self):
        with self.assertRaises(ValueError):
            resolve_capability("not-a-real-capability")

    def test_defined_capability_is_not_available_for_delivery(self):
        unavailable = Capability(
            name="future-capability",
            title="Future",
            purpose="Not available yet",
            delivery_status=CapabilityStatus.DEFINED,
        )
        with patch.dict(CANONICAL_CAPABILITIES, {"future-capability": unavailable}):
            self.assertNotIn("future-capability", available_capabilities())
            with self.assertRaises(ValueError):
                build_execution_packet(
                    objective="Use a future feature",
                    selected_capabilities=["future-capability"],
                )

    def test_delivery_status_is_explicit(self):
        capability = canonical_capability("develop")
        self.assertIn(capability.delivery_status, {CapabilityStatus.DEFINED, CapabilityStatus.AVAILABLE, CapabilityStatus.DELIVERED, CapabilityStatus.ACKNOWLEDGED})

    def test_packet_tracks_capability_delivery_lifecycle(self):
        packet = ExecutionPacket(
            objective="Design a settings page",
            selected_capabilities=["design"],
        )

        delivery = packet.capability_deliveries[0]
        self.assertEqual(delivery.status, CapabilityStatus.AVAILABLE)
        self.assertTrue(delivery.why_selected)
        self.assertEqual(delivery.actor, "executor")
        self.assertEqual(delivery.delivery_method, "project-context")
        self.assertIn(".orchestra/skills/design/SKILL.md", delivery.instruction)
        packet.mark_delivered()
        self.assertEqual(delivery.status, CapabilityStatus.DELIVERED)
        self.assertEqual(packet.acknowledge_capabilities(["design"]), [])
        self.assertEqual(delivery.status, CapabilityStatus.ACKNOWLEDGED)

    def test_execution_packet_contains_selected_capabilities(self):
        packet = ExecutionPacket(
            objective="Add a settings page",
            selected_capabilities=["design", "develop"],
            acceptance_criteria=["settings page renders"],
        )
        self.assertIn("design", packet.selected_capabilities)
        self.assertIn("execution packet", packet.render_human().lower())

    def test_default_validation_status_is_fail_closed(self):
        packet = ResultPacket(task_id="task-closed", status="Failed", summary="Validation pending")
        self.assertFalse(packet.validation_passed)

    def test_execution_packet_resets_acknowledgements_per_attempt(self):
        packet = ExecutionPacket(
            objective="Remediate validation issue",
            selected_capabilities=["check", "develop"],
        )
        packet.mark_delivered()
        self.assertEqual(packet.acknowledge_capabilities(["check"]), ["develop"])
        packet.reset_capability_state()
        self.assertTrue(all(delivery.status == CapabilityStatus.AVAILABLE for delivery in packet.capability_deliveries))
        packet.mark_delivered()
        self.assertEqual(packet.acknowledge_capabilities(["check"]), ["develop"])

    def test_execution_packet_human_render_is_complete_and_round_trips(self):
        packet = ExecutionPacket(
            task_id="render-task-71",
            objective="Change only the named parser rule.",
            approved_scope=["parser rule"],
            approved_paths=["src/parser.py"],
            excluded_paths=[".env"],
            key_decisions=["retain parser API"],
            project_truth=["vision-rev-a"],
            repository_evidence=["src/parser.py inspected"],
            selected_capabilities=["develop"],
            acceptance_criteria=["reject malformed token"],
            validation_requirements=["run parser regression suite"],
            escalation_rules=["stop on API drift"],
            truth_sync_instructions=["update architecture truth if boundary changes"],
            implementation_constraints=["do not read secrets"],
            security_sensitive=True,
            approval_evidence={"decision": "APPROVED", "approved_by": "owner-71"},
        )

        rendered = packet.render_human()
        encoded = json.loads(rendered.split("\n", 1)[1])
        self.assertEqual(encoded, packet.to_dict())
        for value in (
            "render-task-71",
            "parser rule",
            "src/parser.py",
            ".env",
            "retain parser API",
            "vision-rev-a",
            "src/parser.py inspected",
            "run parser regression suite",
            "stop on API drift",
            "update architecture truth if boundary changes",
            "do not read secrets",
            "owner-71",
        ):
            self.assertIn(value, rendered)

    def test_execution_packet_preserves_planner_reasoning_record(self):
        packet = ExecutionPacket(
            objective="Improve recovery",
            planning_basis=["problem: recovery is opaque", "do nothing: incidents persist"],
            requirements={"operational": ["emit a recovery metric"]},
            alternatives_considered=[{"name": "retry", "tradeoff": "simple but bounded"}],
            failure_modes=["timeout"],
            implementation_strategy=["vertical slice"],
            rollout_strategy=["flag then observe"],
            business_decisions_required=["choose support window"],
        )
        encoded = json.loads(packet.render_human().split("\n", 1)[1])
        self.assertEqual(encoded["failure_modes"], ["timeout"])
        self.assertEqual(encoded["alternatives_considered"][0]["name"], "retry")

    def test_actual_task_contract_projection_preserves_machine_critical_planning_state(self):
        objective = Objective(
            id="task-contract-projection",
            statement="Migrate the service to the approved storage contract.",
            rationale="The current schema blocks safe rollout without compatibility checks.",
            expected_outcome="Production-safe migration with rollback plan.",
            impact="high",
            blast_radius="production",
            uncertainty="medium",
            irreversibility="irreversible",
            architectural_decision="Adopt the versioned storage contract with staged cutover.",
            architectural_decision_state="Decided",
            decision_rationale="Only a cautious staged migration preserves integrity and rollback.",
            problem_statement="Data integrity and cutover timing are the true risk drivers.",
            do_nothing_consequence="Users keep operating on the incompatible schema and rollback is impossible.",
            epistemic_notes=["Compatibility is the dominant unknown.", "Cutover must be reversible."],
            requirements={
                "data": ["preserve existing records", "validate parity during rollout"],
                "operations": ["measure error budget", "define rollback trigger"],
            },
            alternatives_considered=[
                {"name": "big bang", "tradeoff": "faster but high risk"},
                {"name": "staged migration", "tradeoff": "slower but reversible"},
            ],
            decision_criteria=["data integrity", "rollback safety", "operational observability"],
            research_questions=["What compatibility window is acceptable?"],
            business_decisions=["choose freeze window"],
            unresolved_blockers=["pending cutover approval"],
            failure_modes=["schema drift", "partial write", "rollback gap"],
            implementation_strategy=["dual-write validation", "shadow reads", "cutover gate"],
            rollout_strategy=["flag traffic", "observe", "promote in stages"],
            included_scope=["storage migration"],
            excluded_scope=["replatform the service"],
            functional_acceptance_criteria=["migration preserves data integrity"],
            architecture_authorized=True,
            security_sensitive=True,
            included_paths=["src/storage.py"],
            excluded_paths=[".env"],
            assumptions=["approved rollback procedure exists"],
            constraints=["do not widen the migration beyond the approved storage contract"],
        )

        task = form_task_contract(
            objective,
            "implementation",
            "Fresh",
            "High",
            "A1",
            ["architect", "develop", "check", "test", "verify"],
        )
        packet = build_execution_packet(
            task_id=task.task_id,
            objective=task.objective,
            approved_scope=task.included_scope,
            approved_paths=task.included_paths,
            excluded_paths=task.excluded_paths,
            selected_capabilities=task.required_capabilities,
            acceptance_criteria=task.functional_acceptance_criteria,
            validation_requirements=task.validation_requirements,
            escalation_rules=task.escalation_conditions,
            truth_sync_instructions=[],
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
        )

        encoded = packet.to_dict()
        self.assertEqual(encoded["planning_basis"][0], "problem: Data integrity and cutover timing are the true risk drivers.")
        self.assertEqual(encoded["requirements"]["data"][0], "preserve existing records")
        self.assertEqual(encoded["alternatives_considered"][1]["name"], "staged migration")
        self.assertEqual(encoded["failure_modes"], ["schema drift", "partial write", "rollback gap"])
        self.assertEqual(encoded["implementation_strategy"][0], "dual-write validation")
        self.assertEqual(encoded["rollout_strategy"][0], "flag traffic")
        self.assertEqual(encoded["business_decisions_required"], ["choose freeze window"])
        self.assertEqual(encoded["unresolved_blockers"], ["pending cutover approval"])
        self.assertIn("src/storage.py", encoded["approved_paths"])
        self.assertIn(".env", encoded["excluded_paths"])

    def test_result_packet_represents_actual_result_state(self):
        packet = ResultPacket(
            task_id="task-7",
            status="COMPLETE",
            summary="Completed settings page update",
            files_changed=["src/app/settings.py"],
            validation_evidence=["pytest -q"],
        )
        self.assertEqual(packet.status, "COMPLETE")
        self.assertIn("settings.py", packet.files_changed[0])

    def test_result_packet_projects_audit_critical_result_contract_fields(self):
        result = successful_result("task-8", ["src/app/settings.py"], ["check"])
        result.risks = ["None identified"]
        result.unknowns = ["None identified"]
        result.decisions_required = ["None"]
        result.architecture_changed = True
        result.repo_truth_materially_changed = True
        result.truth_synchronized = True
        result.validation_passed = False

        packet = build_result_packet(result_contract=result)
        payload = packet.to_dict()
        round_trip = ResultPacket(**payload)

        for field in (
            "task_id",
            "status",
            "summary",
            "actual_scope",
            "files_changed",
            "architecture_impact",
            "runtime_impact",
            "validation_evidence",
            "failures",
            "risks",
            "unknowns",
            "technical_debt_created",
            "technical_debt_removed",
            "architectural_drift",
            "decisions_required",
            "recommendation",
            "aios_handoff",
            "architecture_changed",
            "repo_truth_materially_changed",
            "truth_synchronized",
            "validation_passed",
            "scope_assessment",
            "scope_assessment_source",
            "scope_assessment_evidence",
        ):
            self.assertEqual(payload[field], round_trip.to_dict()[field], field)
        self.assertEqual(packet.files_changed, result.files_changed)
        self.assertEqual(packet.validation_evidence, result.validation_evidence)
        self.assertEqual(packet.aios_handoff, result.aios_handoff)
        self.assertTrue(packet.repo_truth_materially_changed)
        self.assertTrue(packet.truth_synchronized)
        self.assertFalse(packet.validation_passed)

    def test_result_packet_human_render_includes_validation_evidence(self):
        result = successful_result("evidence-render", ["src/evidence.py"], ["pytest -q"])
        result.validation_evidence[0]["evidence_origin"] = "independently-re-run"
        packet = build_result_packet(result_contract=result)

        rendered = packet.render_human()
        encoded = json.loads(rendered.split("\n", 1)[1])
        self.assertEqual(encoded, packet.to_dict())
        self.assertIn("pytest -q", rendered)
        self.assertIn("independently-re-run", rendered)
        self.assertIn("status", rendered)
        self.assertIn("scope_assessment_evidence", rendered)

    def test_thin_completed_result_packet_reports_missing_audit_fields(self):
        packet = ResultPacket(
            task_id="thin",
            status="Completed",
            summary="Done",
            files_changed=["src.py"],
        )

        self.assertIn("actual_scope", packet.missing_fields())
        self.assertIn("validation_evidence", packet.missing_fields())
        self.assertIn("aios_handoff", packet.missing_fields())

    def test_evidence_packet_keeps_repository_evidence_bounded(self):
        packet = EvidencePacket(
            scope="settings feature",
            repository_facts=["one", "two", "three"],
            inspected_paths=["src/settings.py"],
            commands=["rg settings src"],
            unknowns=["runtime behavior not checked"],
            max_items=2,
        )
        self.assertEqual(len(packet.repository_facts), 2)
        self.assertIn("src/settings.py", packet.to_dict()["inspected_paths"])
        self.assertIn("runtime behavior not checked", packet.to_dict()["unknowns"])

    def test_route_capabilities_only_returns_canonical_names(self):
        objective = Objective(
            id="obj-1",
            statement="Document the new capability packet workflow.",
            kind="documentation",
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )

        capabilities = route_capabilities(objective, "documentation", "Low", "Fresh")

        self.assertTrue(capabilities)
        self.assertTrue(set(capabilities).issubset(set(CANONICAL_CAPABILITIES)))

    def test_explicit_required_capability_is_selected(self):
        objective = Objective(
            id="required-design",
            statement="Update the consumer interface",
            kind="implementation",
            required_capability="design",
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )

        capabilities = route_capabilities(objective, "implementation", "Low", "Fresh")

        self.assertIn("design", capabilities)

    def test_material_ui_objective_selects_design_without_keywords(self):
        objective = Objective(
            id="material-ui",
            statement="Adjust the consumer interface",
            kind="implementation",
            material_ui=True,
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )

        capabilities = route_capabilities(objective, "implementation", "Low", "Fresh")

        self.assertIn("design", capabilities)
        self.assertEqual(capabilities.count("design"), 1)

    def test_material_ui_and_explicit_design_do_not_duplicate_capability(self):
        objective = Objective(
            id="material-ui-explicit",
            statement="Adjust the consumer interface",
            kind="implementation",
            required_capability="design",
            material_ui=True,
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )

        capabilities = route_capabilities(objective, "implementation", "Low", "Fresh")

        self.assertEqual(capabilities.count("design"), 1)

    def test_non_ui_objective_routing_does_not_add_design(self):
        objective = Objective(
            id="non-ui",
            statement="Update service behavior",
            kind="implementation",
            material_ui=False,
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )

        capabilities = route_capabilities(objective, "implementation", "Low", "Fresh")

        self.assertNotIn("design", capabilities)

    def test_core_control_plane_does_not_hardcode_provider_branches(self):
        root = Path(__file__).resolve().parents[1]
        for filename in ("policy.py", "loop.py", "executor.py"):
            source = (root / "aios_control" / filename).read_text().lower()
            for provider in ("copilot", "codex", "claude code", "cursor", "gemini"):
                self.assertNotIn(provider, source, filename)

    def test_duplicate_packet_modules_are_not_retained(self):
        root = Path(__file__).resolve().parents[1] / "aios_control"
        self.assertFalse((root / "packets.py").exists())
        self.assertFalse((root / "transport.py").exists())
        self.assertFalse((root / "capability.py").exists())

    def test_execution_packet_is_used_as_the_user_workflow_boundary(self):
        packet = build_execution_packet(
            objective="Design the settings flow",
            selected_capabilities=["design", "develop"],
            acceptance_criteria=["settings page renders"],
            validation_requirements=["check", "test"],
        )

        self.assertEqual(packet.selected_capabilities, ["design", "develop"])
        self.assertIn("execution packet", packet.render_human().lower())

    def test_control_loop_sends_packet_with_executor_projection(self):
        class RecordingExecutor(ReferenceExecutor):
            def start(self, task):
                self.received = task
                return super().start(task)

        objective = Objective(
            id="packet-loop",
            statement="Update a documentation note",
            kind="documentation",
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
            included_scope=["docs/note.md"],
            functional_acceptance_criteria=["note exists"],
        )
        executor = RecordingExecutor(
            [successful_result("packet-loop", ["docs/note.md"], ["check"])]
        )

        outcome = run_control_loop(objective, fresh_truth(), executor)

        self.assertEqual(outcome.status, "COMPLETE")
        self.assertIsInstance(executor.received, ExecutionPacket)
        self.assertTrue(executor.received.capability_instructions)
        self.assertTrue(
            all(
                delivery.status == CapabilityStatus.ACKNOWLEDGED
                for delivery in executor.received.capability_deliveries
            )
        )

    def test_design_is_actionably_delivered_without_skill_discovery(self):
        class RecordingExecutor(ReferenceExecutor):
            def start(self, packet):
                self.received = packet
                return super().start(packet)

        objective = Objective(
            id="design-chain",
            statement="Design the consumer settings interface",
            kind="implementation",
            required_capability="design",
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )
        executor = RecordingExecutor(
            [successful_result("design-chain", ["DESIGN.md"], ["check", "verify"])]
        )

        outcome = run_control_loop(objective, fresh_truth(), executor)

        design_delivery = next(
            item
            for item in executor.received.capability_deliveries
            if item.capability_name == "design"
        )
        self.assertEqual(outcome.status, "COMPLETE")
        self.assertEqual(design_delivery.actor, "executor")
        self.assertEqual(design_delivery.delivery_method, "project-context")
        self.assertEqual(design_delivery.status, CapabilityStatus.ACKNOWLEDGED)
        self.assertIn(".orchestra/skills/design/SKILL.md", design_delivery.instruction)
        self.assertNotIn("product-specific", design_delivery.instruction)

    def test_unacknowledged_capability_delivery_fails_closed(self):
        class UnacknowledgingExecutor(ReferenceExecutor):
            def start(self, task):
                handle = super().start(task)
                handle.acknowledged_capabilities = []
                return handle

        objective = Objective(
            id="missing-ack",
            statement="Update a documentation note",
            kind="documentation",
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )
        executor = UnacknowledgingExecutor()

        outcome = run_control_loop(objective, fresh_truth(), executor)

        self.assertEqual(outcome.status, "ESCALATED")
        self.assertEqual(outcome.gate, "capability-delivery-unverified")
        self.assertTrue(executor.cancelled)
        self.assertTrue(
            all(
                delivery.status == CapabilityStatus.DELIVERED
                for delivery in outcome.execution_packet.capability_deliveries
            )
        )

    def test_executor_accepts_packet_boundary_input(self):
        packet = ExecutionPacket(
            objective="Implement the settings flow",
            selected_capabilities=["develop"],
            acceptance_criteria=["feature works"],
        )

        executor = ReferenceExecutor()
        handle = executor.start(packet)

        self.assertEqual(handle.task_id, packet.task_id)
        self.assertTrue(handle.task_id)
        self.assertEqual(handle.state, "started")


if __name__ == "__main__":
    unittest.main()
