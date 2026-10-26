import unittest

from aios_control.acceptance import audit_acceptance
from aios_control.contracts import Objective
from aios_control.evaluation import ADVERSARIAL_SCENARIOS, POSITIVE_SCENARIOS
from aios_control.executor import successful_result
from aios_control.policy import assess_risk, route_capabilities
from aios_control.audit import audit_result
from aios_control.policy import form_task_contract


class EvaluationScenarioTest(unittest.TestCase):
    def test_adversarial_inventory_is_complete_and_numbered(self):
        self.assertEqual(len(ADVERSARIAL_SCENARIOS), 30)
        self.assertEqual(
            tuple(item.scenario_id for item in ADVERSARIAL_SCENARIOS),
            tuple(str(index) for index in range(1, 31)),
        )
        self.assertGreaterEqual(len(POSITIVE_SCENARIOS), 7)

    def test_characteristic_routing_is_selective(self):
        objective = Objective(
            id="route-material",
            statement="Migrate the shared authorization data model and release it safely",
            kind="implementation",
            material_ui=False,
            security_sensitive=True,
            shared_component_change=True,
            database_migration=True,
            operational_change=True,
            specialized_domain=True,
            performance_sensitive=True,
            impact="high",
            blast_radius="wide",
            uncertainty="medium",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )
        routed = route_capabilities(objective, "implementation", assess_risk(objective), "Fresh")
        self.assertEqual(assess_risk(objective), "High")
        for capability in (
            "security",
            "impact-analysis",
            "data-integrity",
            "release",
            "domain-research",
            "performance",
        ):
            self.assertIn(capability, routed)

        trivial = Objective(
            id="route-trivial",
            statement="Fix a typo in the README",
            kind="documentation",
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
        )
        trivial_routed = route_capabilities(trivial, "documentation", "Low", "Fresh")
        self.assertNotIn("security", trivial_routed)
        self.assertNotIn("design", trivial_routed)

    def test_characteristic_risk_floor_is_conservative(self):
        security = Objective(
            id="risk-security",
            statement="Change authorization checks",
            kind="implementation",
            security_sensitive=True,
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
        )
        ui = Objective(
            id="risk-ui",
            statement="Polish a customer screen",
            kind="implementation",
            material_ui=True,
            impact="low",
            blast_radius="isolated",
            uncertainty="low",
            irreversibility="reversible",
        )
        self.assertEqual(assess_risk(security), "High")
        self.assertEqual(assess_risk(ui), "Medium")

    def test_missing_acceptance_evidence_blocks_material_completion(self):
        objective = Objective(
            id="material-acceptance",
            statement="Update a customer settings screen",
            kind="implementation",
            material_ui=True,
            impact="medium",
            blast_radius="module",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
            functional_acceptance_criteria=["customer can save settings"],
            acceptance_requirements={"experience": ["screen is understandable"]},
        )
        task = form_task_contract(
            objective,
            "implementation",
            "Fresh",
            "Medium",
            "A2",
            route_capabilities(objective, "implementation", "Medium", "Fresh"),
        )
        result = successful_result("material-acceptance", ["src/settings.py"], ["check", "test"])
        finding = audit_result(task, result)
        self.assertEqual(finding.outcome, "REMEDIATE")
        self.assertEqual(finding.acceptance_matrix_status, "blocked")
        self.assertFalse(finding.acceptance_criteria_satisfied)

    def test_simulation_does_not_prove_live_experience(self):
        objective = Objective(
            id="simulation-boundary",
            statement="Validate the customer checkout flow",
            kind="validation",
            material_ui=True,
            impact="medium",
            blast_radius="module",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
            acceptance_requirements={"functional": ["customer can complete checkout"]},
        )
        task = form_task_contract(objective, "validation", "Fresh", "Medium", "A2", ["governance", "check", "test"])
        result = successful_result("simulation-boundary", [], ["check", "test"])
        result.acceptance_evidence = [{
            "criterion_id": "functional-1",
            "status": "PASS",
            "method": "reference simulation",
            "observed_result": "simulated success",
            "evidence_origin": "reference-simulation",
        }]
        acceptance = audit_acceptance(task, result)
        self.assertFalse(acceptance.satisfied)

    def test_complete_matrix_requires_observed_method_environment_and_provenance(self):
        objective = Objective(
            id="matrix-pass",
            statement="Verify a customer settings screen",
            kind="validation",
            material_ui=True,
            impact="medium",
            blast_radius="module",
            uncertainty="low",
            irreversibility="reversible",
            architectural_decision_state="Decided",
            acceptance_requirements={"experience": ["screen is understandable"]},
        )
        task = form_task_contract(objective, "validation", "Fresh", "Medium", "A2", ["governance", "check", "test"])
        result = successful_result("matrix-pass", ["src/settings.py"], ["check", "test"])
        result.acceptance_evidence = [{
            "criterion_id": "experience-1",
            "status": "PASS",
            "method": "reviewed rendered screen at mobile viewport",
            "environment": "local preview, 390x844",
            "observed_result": "controls remain discoverable and readable",
            "evidence_origin": "directly-observed",
            "visual_reviewed": True,
        }]
        acceptance = audit_acceptance(task, result)
        self.assertTrue(acceptance.satisfied)


if __name__ == "__main__":
    unittest.main()
