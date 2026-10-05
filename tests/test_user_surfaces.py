import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class UserSurfaceTest(unittest.TestCase):
    def test_planner_repository_access_is_an_absolute_executor_boundary(self):
        planner = " ".join((ROOT / "PLANNER.md").read_text().split())
        guide = " ".join((ROOT / "ORCHESTRA-GUIDE.md").read_text().split())
        readme = " ".join((ROOT / "README.md").read_text().split())
        architecture = " ".join((ROOT / ".aios" / "architecture.md").read_text().split())
        authority = " ".join((ROOT / ".aios" / "governance" / "authority.md").read_text().split())

        self.assertIn("has no direct access to the consumer repository", planner)
        self.assertIn("Do not inspect the consumer repository directly", planner)
        self.assertIn("even when the chat environment exposes", planner)
        self.assertIn("does not turn the Planner into an Executor", planner)
        self.assertIn("the Executor inspects the requested repository area", planner)
        self.assertIn("human supplies that packet to you", planner)
        self.assertNotIn("You may not have direct access", planner)
        self.assertNotIn("your specific environment genuinely has repository access", planner)
        self.assertIn("no direct consumer-repository", guide)
        self.assertIn("You have no direct access to the consumer repository", guide)
        self.assertIn("does not change this boundary", guide)
        self.assertIn("no direct consumer-repository", readme)
        self.assertIn("does not inspect files, run commands, or mutate the repository", architecture)
        self.assertIn("no direct consumer-repository access", authority)

    def test_planner_missing_repository_facts_use_the_transported_evidence_flow(self):
        planner = " ".join((ROOT / "PLANNER.md").read_text().split())
        guide = " ".join((ROOT / "ORCHESTRA-GUIDE.md").read_text().split())
        handoff = " ".join((ROOT / "HANDOFF.md").read_text().split())

        for surface in (planner, guide, handoff):
            self.assertIn("Evidence Request", surface)
            self.assertIn("EvidencePacket", surface)
            self.assertIn("Executor", surface)
        self.assertIn("The human transports it to the Executor", planner)
        self.assertIn("the Executor inspects the requested repository area", planner)
        self.assertIn("the human supplies that packet to you", planner)
        self.assertIn("The Planner never accesses the consumer repository directly", guide)
        self.assertIn("human then supplies that packet to the Planner", handoff)

    def test_git_authorship_policy_is_owner_default_and_explicitly_authorizable(self):
        authority = (ROOT / ".aios" / "governance" / "authority.md").read_text()
        executor = (ROOT / "EXECUTOR.md").read_text()
        git_skill = (ROOT / "skills" / "develop" / "flow" / "git.md").read_text()
        sync_prompt = (ROOT / "skills" / "sync" / "agent-prompt.md").read_text()
        test_skill = (ROOT / "skills" / "test" / "SKILL.md").read_text()
        audit_greenfield = (ROOT / "skills" / "audit" / "modes" / "greenfield.md").read_text()

        for surface in (authority, executor, git_skill, sync_prompt, test_skill, audit_greenfield):
            self.assertIn("AI/tool", surface)
            self.assertIn("Business Owner", surface)
        self.assertIn("Commit identity belongs to the human/project owner", authority)
        self.assertIn("Pushes require explicit Business Owner authorization", " ".join(authority.split()))
        self.assertIn("repository's existing author and committer identity", executor)
        self.assertIn("Do not add an AI/tool co-author trailer by default", executor)
        self.assertIn("Never change `user.name`, `user.email`", git_skill)
        self.assertIn("stage only the intended", executor)
        self.assertIn("Do not push unless the Business Owner explicitly authorizes", executor)
        self.assertIn("this rule applies to every provider and tool", git_skill)
        self.assertIn("repository owner's existing author and committer identity", git_skill)
        self.assertIn("explicitly authorizes that specific attribution", git_skill)

    def test_single_planner_surface_and_packet_reference(self):
        self.assertTrue((ROOT / "PLANNER.md").is_file())
        self.assertIn("[PLANNER.md](PLANNER.md)", (ROOT / "ORCHESTRA-GUIDE.md").read_text())
        self.assertIn("Execution Packet", (ROOT / "HANDOFF.md").read_text())
        self.assertIn("Result Packet", (ROOT / "HANDOFF.md").read_text())
        planner = " ".join((ROOT / "PLANNER.md").read_text().split())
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
