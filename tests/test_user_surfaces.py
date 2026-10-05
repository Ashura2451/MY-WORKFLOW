import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class UserSurfaceTest(unittest.TestCase):
    def test_single_planner_surface_and_packet_reference(self):
        self.assertTrue((ROOT / "PLANNER.md").is_file())
        self.assertIn("[PLANNER.md](PLANNER.md)", (ROOT / "ORCHESTRA-GUIDE.md").read_text())
        self.assertIn("Execution Packet", (ROOT / "HANDOFF.md").read_text())
        self.assertIn("Result Packet", (ROOT / "HANDOFF.md").read_text())
        planner = (ROOT / "PLANNER.md").read_text()
        self.assertIn("Truth Sync Boundary", planner)
        self.assertIn("does not write, commit, or directly synchronize", planner)

    def test_planner_modernization_review_is_proportional_and_non_prescriptive(self):
        planner = (ROOT / "PLANNER.md").read_text()
        section = planner.split(
            "### Existing-Project Modernization and Architecture Fitness", 1
        )[1]
        review = " ".join(section.split())
        for classification in ["KEEP", "IMPROVE IN PLACE", "REPLACE", "INVESTIGATE", "DEFER"]:
            self.assertIn(f"**{classification}**", review)
        self.assertIn("For a small isolated task", review)
        self.assertIn("no material concern identified for this task", review)
        self.assertIn("Evaluate plausible alternatives independently", review)
        self.assertIn("Remain provider-neutral", review)
        self.assertIn("Recommend replacement only when a concrete benefit", review)
        self.assertIn("does not create a separate packet", review)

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
            "Execution Packet",
            "Result Packet",
            "Truth Sync Instruction",
        ]:
            self.assertIn(label, guide)
        self.assertIn("clinic management system", guide)
        self.assertIn("payment workflow", guide)
        self.assertIn("canonical `design`", guide)
        self.assertIn("global or provider-native skill discovery is not required", guide)

    def test_removed_root_entrypoints_stay_absent(self):
        for name in [
            "Generate_architecture.md",
            "Generate_vision.md",
            "master_planner_prompt.md",
            "repository_truth_prompt.md",
            "implementation_report_schema.md",
        ]:
            self.assertFalse((ROOT / name).exists(), name)

    def test_primary_surfaces_do_not_offer_old_packet_choice(self):
        for name in ["README.md", "ORCHESTRA-GUIDE.md", "PLANNER.md", "EXECUTOR.md", "HANDOFF.md"]:
            text = (ROOT / name).read_text().lower()
            self.assertNotIn("copy the execution brief", text, name)
            self.assertNotIn("copy the orchestra session", text, name)


if __name__ == "__main__":
    unittest.main()
