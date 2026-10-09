from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import aios_control
from aios_control.contracts import Objective
from aios_control.executor import ReferenceExecutor, successful_result
from aios_control.init import _bundle_template_root, sync_repository_truth
from aios_control.loop import run_control_loop
from aios_control.policy import assess_truth
from aios_control.repo import observe_repository

ROOT = Path(__file__).resolve().parents[1]
SOURCE_CHECKOUT = (
    Path(aios_control.__file__).resolve().parents[1] / "pyproject.toml"
).is_file()


def _git(repo: Path, *args: str) -> None:
    subprocess.run(
        ["git", *args],
        cwd=repo,
        check=True,
        capture_output=True,
        text=True,
    )


def _commit(repo: Path, message: str) -> None:
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", message)


def _truth_objective(
    task_id: str,
    target_paths: list[str],
    instructions: list[str],
    *,
    architecture_authorized: bool = False,
    decision_state: str = "Unknown",
    decision: str = "",
    rationale: str = "",
) -> Objective:
    return Objective(
        id=task_id,
        statement="Apply only the authorized canonical truth updates.",
        kind="truth-sync",
        rationale="Recover canonical truth from transported repository evidence.",
        expected_outcome="Updated truth is reviewed and repository freshness is verified.",
        architectural_decision=decision,
        architectural_decision_state=decision_state,
        architecture_authorized=architecture_authorized,
        decision_rationale=rationale,
        load_bearing=".aios/architecture.md" in target_paths,
        included_scope=["Apply the Truth Sync Instructions; do not implement product changes."],
        included_paths=target_paths,
        truth_sync_instructions=instructions,
        functional_acceptance_criteria=[
            "Only the explicitly authorized truth files change.",
            "Truth status is validated before engineering resumes.",
        ],
        impact="low",
        blast_radius="isolated",
        uncertainty="low",
        irreversibility="reversible",
    )


class ApplyingTruthSyncExecutor(ReferenceExecutor):
    def __init__(self, result, apply_instruction):
        super().__init__([result])
        self.apply_instruction = apply_instruction
        self.packet = None

    def start(self, packet):
        self.packet = packet
        return super().start(packet)

    def result(self, handle):
        self.apply_instruction()
        return super().result(handle)


class TruthRecoveryWorkflowTest(unittest.TestCase):
    def test_authorized_architecture_recovery_completes_before_work_resumes(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            aios = repo / ".aios"
            aios.mkdir()
            vision_path = aios / "vision.md"
            architecture_path = aios / "architecture.md"
            repo_truth_path = aios / "repo_truth.md"
            vision_path.write_text(
                "# Approved intent\nProtect customer data and preserve reliable transactions.\n",
                encoding="utf-8",
            )
            vision_before = vision_path.read_bytes()
            architecture_path.write_text(
                "# Intended architecture\nUse PostgreSQL for persistence.\n",
                encoding="utf-8",
            )
            truth_content = (_bundle_template_root() / "repo_truth.md").read_text(
                encoding="utf-8"
            )
            truth_content = truth_content.replace(
                "Initialization status: UNINITIALIZED TEMPLATE.",
                "Initialization status: PARTIAL OBSERVATION.",
                1,
            )
            repo_truth_path.write_text(truth_content, encoding="utf-8")
            (repo / "README.md").write_text(
                "# Prototype\nObserved persistence implementation uses SQLite.\n",
                encoding="utf-8",
            )
            _git(repo, "init", "-b", "main")
            _git(repo, "config", "user.name", "ORCHESTRA Workflow Test")
            _git(repo, "config", "user.email", "orchestra-test@example.invalid")
            _commit(repo, "seed incomplete truth and conflicting implementation")

            env = os.environ.copy()
            if SOURCE_CHECKOUT:
                env["PYTHONPATH"] = str(ROOT)
            else:
                env.pop("PYTHONPATH", None)
            metadata_refresh = subprocess.run(
                [sys.executable, "-m", "aios_control", "sync-repo-truth"],
                cwd=repo,
                env=env,
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertIn("Truth completeness: Partial.", metadata_refresh.stdout)
            self.assertIn("ARCHITECTURE DECISION REQUIRED", metadata_refresh.stdout)
            _commit(repo, "record deterministic repository metadata")
            initial_snapshot = observe_repository(repo)
            self.assertEqual(assess_truth(initial_snapshot), "Unknown")
            truth_inspection = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "aios_control",
                    "inspect-truth",
                    "--live",
                    "--verbose",
                ],
                cwd=repo,
                env=env,
                capture_output=True,
                text=True,
                check=True,
            )
            inspected_metadata = json.loads(truth_inspection.stdout)
            self.assertEqual(inspected_metadata["status"], "Unknown")
            self.assertEqual(inspected_metadata["project_truth_state"], "Partial")
            self.assertEqual(architecture_path.read_bytes(), b"# Intended architecture\nUse PostgreSQL for persistence.\n")
            self.assertEqual(vision_path.read_bytes(), vision_before)
            self.assertIn("SQLite", (repo / "README.md").read_text(encoding="utf-8"))

            observed_reality = (
                "Initialization status: ESTABLISHED OBSERVATION.\n"
                "Repository evidence: README.md describes the prototype's SQLite persistence.\n"
                "Uncertainty: production deployment and data migration state were not inspected.\n"
            )
            reality_instruction = (
                "Target canonical file: .aios/repo_truth.md\n"
                "Record observed SQLite persistence from README.md; preserve the uninspected "
                "production and migration unknowns."
            )
            reality_result = successful_result(
                "record-observed-reality", [".aios/repo_truth.md"], ["check"]
            )
            reality_result.repo_truth_materially_changed = True
            reality_result.truth_synchronized = True
            reality_result.aios_handoff.update(
                {
                    "truth_sync_requested": True,
                    "truth_sync_applied": True,
                    "truth_sync_verified": True,
                }
            )

            def record_observed_reality():
                original = repo_truth_path.read_text(encoding="utf-8")
                self.assertIn("Initialization status: PARTIAL OBSERVATION.", original)
                repo_truth_path.write_text(
                    original.replace(
                        "Initialization status: PARTIAL OBSERVATION.\n",
                        observed_reality,
                        1,
                    ),
                    encoding="utf-8",
                )
                _commit(repo, "record inspected repository reality")
                sync_repository_truth(repo)
                _commit(repo, "refresh repository metadata after inspection")
                self.assertEqual(assess_truth(observe_repository(repo)), "Fresh")

            reality_executor = ApplyingTruthSyncExecutor(
                reality_result, record_observed_reality
            )
            reality_objective = _truth_objective(
                "record-observed-reality",
                [".aios/repo_truth.md"],
                [reality_instruction],
            )
            reality_outcome = run_control_loop(
                reality_objective, initial_snapshot, reality_executor
            )
            self.assertEqual(reality_outcome.status, "COMPLETE")
            self.assertTrue(reality_outcome.synchronized)
            reality_packet = reality_executor.packet
            assert reality_packet is not None
            self.assertEqual(
                reality_packet.truth_sync_instructions, [reality_instruction]
            )
            self.assertEqual(assess_truth(observe_repository(repo)), "Fresh")
            self.assertIn("SQLite", repo_truth_path.read_text(encoding="utf-8"))
            self.assertIn("PostgreSQL", architecture_path.read_text(encoding="utf-8"))

            unresolved = Objective(
                id="resolve-database-architecture",
                statement="Resolve whether PostgreSQL remains the intended database.",
                kind="architecture",
                architectural_decision_state="Unknown",
                load_bearing=True,
                impact="low",
                blast_radius="isolated",
                uncertainty="low",
                irreversibility="reversible",
            )
            blocked_executor = ReferenceExecutor(
                [successful_result(unresolved.id, [".aios/architecture.md"])]
            )
            blocked = run_control_loop(
                unresolved, observe_repository(repo), blocked_executor
            )
            self.assertEqual(blocked.status, "BLOCKED")
            self.assertEqual(blocked.gate, "architecture-required")
            self.assertEqual(blocked_executor.started_tasks, [])

            unauthorized_instruction = (
                "Target canonical file: .aios/architecture.md\n"
                "No ratified Business Owner decision is supplied."
            )
            unauthorized = _truth_objective(
                "unauthorized-architecture-sync",
                [".aios/architecture.md", ".aios/repo_truth.md"],
                [unauthorized_instruction],
            )
            unauthorized_executor = ReferenceExecutor(
                [successful_result(unauthorized.id, [".aios/architecture.md"])]
            )
            architecture_before = architecture_path.read_bytes()
            unauthorized_outcome = run_control_loop(
                unauthorized, observe_repository(repo), unauthorized_executor
            )
            self.assertEqual(unauthorized_outcome.status, "BLOCKED")
            self.assertEqual(unauthorized_outcome.gate, "truth-sync-authorization")
            self.assertEqual(unauthorized_executor.started_tasks, [])
            self.assertEqual(architecture_path.read_bytes(), architecture_before)

            decisions = aios / "decisions"
            decisions.mkdir()
            decision_path = decisions / "DB-001.md"
            decision_path.write_text(
                "# Decision: Adopt SQLite for the current application\n\n"
                "- Status: Ratified\n"
                "- Decision: The Business Owner explicitly approves SQLite as the "
                "intended architecture for this application.\n"
                "- Approved by: Business Owner (isolated workflow test)\n"
                "- Context: The Executor's EvidencePacket records the current "
                "SQLite implementation. PostgreSQL remains an unimplemented prior intention.\n"
                "- Options considered: Continue with PostgreSQL or adopt SQLite.\n"
                "- Selected approach: Adopt SQLite.\n"
                "- Rationale: Align intended architecture to the verified implementation.\n"
                "- Tradeoffs: The prototype evidence does not establish production suitability.\n"
                "- Consequences: Production deployment and data migration remain unverified.\n"
                "- Confidence: Medium, pending deployment and migration evidence.\n"
                "- Assumptions: The inspected README accurately describes the prototype.\n"
                "- Acceptance criteria: `.aios/architecture.md` identifies SQLite as intended.\n",
                encoding="utf-8",
            )
            _commit(repo, "record explicit architecture decision")
            sync_repository_truth(repo)
            _commit(repo, "refresh metadata after decision record")
            self.assertEqual(assess_truth(observe_repository(repo)), "Fresh")
            self.assertIn(
                "PostgreSQL", architecture_path.read_text(encoding="utf-8")
            )
            self.assertIn("Status: Ratified", decision_path.read_text(encoding="utf-8"))
            self.assertIn("SQLite", repo_truth_path.read_text(encoding="utf-8"))

            authorized_instructions = [
                "Target canonical file: .aios/architecture.md\n"
                "Decision reference: .aios/decisions/DB-001.md (Ratified by "
                "the Business Owner).\n"
                "Update intended persistence to SQLite and retain migration/deployment "
                "uncertainty.",
                "Target canonical file: .aios/repo_truth.md\n"
                "Record observed SQLite persistence from inspected evidence and retain "
                "unverified deployment and migration facts.",
            ]
            approved_objective = _truth_objective(
                "apply-ratified-architecture",
                [".aios/architecture.md", ".aios/repo_truth.md"],
                authorized_instructions,
                architecture_authorized=True,
                decision_state="Decided",
                decision="Adopt SQLite as ratified in .aios/decisions/DB-001.md",
                rationale=(
                    "Explicit Business Owner approval is recorded in the "
                    ".aios/decisions/DB-001.md decision record."
                ),
            )
            approved_result = successful_result(
                approved_objective.id,
                [".aios/architecture.md", ".aios/repo_truth.md"],
                ["check"],
                architecture_changed=True,
            )
            approved_result.truth_synchronized = True
            approved_result.aios_handoff.update(
                {
                    "truth_sync_requested": True,
                    "truth_sync_applied": True,
                    "truth_sync_verified": True,
                }
            )

            def apply_ratified_architecture():
                self.assertEqual(
                    approved_objective.architectural_decision_state, "Decided"
                )
                self.assertTrue(approved_objective.architecture_authorized)
                self.assertIn(
                    ".aios/decisions/DB-001.md", authorized_instructions[0]
                )
                architecture_path.write_text(
                    "# Intended architecture\n"
                    "Use SQLite for persistence in the current application.\n"
                    "Production deployment and migration remain unverified.\n\n"
                    "## Architecture Decisions and Evolution\n\n"
                    "See `.aios/decisions/DB-001.md` (Ratified).\n",
                    encoding="utf-8",
                )
                current_truth = repo_truth_path.read_text(encoding="utf-8")
                repo_truth_path.write_text(
                    current_truth
                    + "\nArchitecture decision: .aios/decisions/DB-001.md ratifies "
                    "SQLite; repository evidence remains limited to README.md.\n",
                    encoding="utf-8",
                )
                _commit(repo, "apply authorized architecture truth sync")
                sync_repository_truth(repo)
                _commit(repo, "refresh repository metadata after truth sync")
                self.assertEqual(vision_path.read_bytes(), vision_before)
                self.assertIn(
                    "SQLite", architecture_path.read_text(encoding="utf-8")
                )
                self.assertEqual(assess_truth(observe_repository(repo)), "Fresh")

            approved_executor = ApplyingTruthSyncExecutor(
                approved_result, apply_ratified_architecture
            )
            approved_outcome = run_control_loop(
                approved_objective,
                observe_repository(repo),
                approved_executor,
            )
            self.assertEqual(
                approved_outcome.status,
                "COMPLETE",
                f"{approved_outcome.message}: {approved_outcome.audit}; "
                f"{approved_outcome.stages}",
            )
            self.assertTrue(approved_outcome.synchronized)
            approved_packet = approved_executor.packet
            assert approved_packet is not None
            self.assertEqual(
                approved_packet.truth_sync_instructions, authorized_instructions
            )
            self.assertEqual(
                approved_packet.architectural_decision_state, "Decided"
            )
            self.assertTrue(approved_packet.architecture_authorized)
            self.assertEqual(
                approved_packet.decision_rationale,
                approved_objective.decision_rationale,
            )
            self.assertEqual(
                approved_packet.to_dict()["architecture_authorized"], True
            )
            self.assertEqual(vision_path.read_bytes(), vision_before)
            self.assertEqual(assess_truth(observe_repository(repo)), "Fresh")
            self.assertEqual(
                (repo / "README.md").read_text(encoding="utf-8").count("SQLite"), 1
            )

            resumed_objective = Objective(
                id="resume-engineering",
                statement="Proceed with the previously blocked engineering task.",
                kind="documentation",
                architectural_decision_state="Decided",
                impact="low",
                blast_radius="isolated",
                uncertainty="low",
                irreversibility="reversible",
            )
            resumed_executor = ReferenceExecutor(
                [successful_result(resumed_objective.id, ["README.md"], ["check"])]
            )
            resumed = run_control_loop(
                resumed_objective,
                observe_repository(repo),
                resumed_executor,
            )
            self.assertEqual(resumed.status, "COMPLETE")
            self.assertEqual(len(resumed_executor.started_tasks), 1)


if __name__ == "__main__":
    unittest.main()
