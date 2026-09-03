import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class UserSurfaceTest(unittest.TestCase):
    def test_single_planner_surface_and_session_reference(self):
        self.assertTrue((ROOT / "PLANNER.md").is_file())
        self.assertIn("[PLANNER.md](PLANNER.md)", (ROOT / "ORCHESTRA-GUIDE.md").read_text())
        self.assertIn("ORCHESTRA Session", (ROOT / "HANDOFF.md").read_text())
        planner = (ROOT / "PLANNER.md").read_text()
        self.assertIn("Truth Sync Boundary", planner)
        self.assertIn("does not write, commit, or directly synchronize", planner)

    def test_beginner_guide_has_copyable_workflow_blocks(self):
        guide = (ROOT / "ORCHESTRA-GUIDE.md").read_text()
        self.assertIn("orchestra --help", guide)
        self.assertIn("orchestra --version", guide)
        self.assertIn("orchestra docs-path", guide)
        self.assertIn("~/.orchestra/venv", guide)
        self.assertIn("~/.local/bin", guide)
        self.assertIn("multiple", guide)
        for label in [
            "PLANNER STARTER",
            "EXECUTOR HANDOFF",
            "PLANNER AUDIT RETURN",
            "EVIDENCE REQUEST",
            "EVIDENCE RESPONSE",
            "Truth Sync Instruction",
        ]:
            self.assertIn(label, guide)
        self.assertIn("clinic management system", guide)
        self.assertIn("payment workflow", guide)

    def test_removed_root_entrypoints_stay_absent(self):
        for name in [
            "Generate_architecture.md",
            "Generate_vision.md",
            "master_planner_prompt.md",
            "repository_truth_prompt.md",
            "implementation_report_schema.md",
        ]:
            self.assertFalse((ROOT / name).exists(), name)


if __name__ == "__main__":
    unittest.main()
