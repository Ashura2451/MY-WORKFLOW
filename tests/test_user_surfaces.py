import re
import tempfile
import unittest
from pathlib import Path

from aios_control.init import init_aios


ROOT = Path(__file__).resolve().parents[1]


class UserSurfaceTest(unittest.TestCase):
    def test_planner_repository_access_is_an_absolute_executor_boundary(self):
        planner = " ".join((ROOT / "PLANNER.md").read_text().split())
        guide = " ".join((ROOT / "ORCHESTRA-GUIDE.md").read_text().split())
        readme = " ".join((ROOT / "README.md").read_text().split())
        authority = " ".join((ROOT / "governance" / "authority.md").read_text().split())

        self.assertIn("has no direct access to the consumer repository", planner)
        self.assertIn("Do not inspect the consumer repository directly", planner)
        self.assertIn("Tool availability in the chat platform never grants", planner)
        self.assertIn("does not turn the Planner into an Executor", planner)
        self.assertIn("Executor inspects the requested repository area", planner)
        self.assertIn("human supplies that packet to you", planner)
        self.assertNotIn("You may not have direct access", planner)
        self.assertNotIn("your specific environment genuinely has repository access", planner)
        self.assertIn("no direct consumer-repository", guide)
        self.assertIn("You have no direct access to the consumer repository", guide)
        self.assertIn("does not change this boundary", guide)
        self.assertIn("no direct consumer-repository", readme)
        self.assertIn("no direct consumer-repository access", authority)
        self.assertFalse((ROOT / ".aios").exists())

    def test_planner_contract_prohibits_conditional_access_and_repository_operations(self):
        planner = " ".join((ROOT / "PLANNER.md").read_text().split())

        forbidden_exceptions = [
            r"\bmay not have direct access\b",
            r"\byour specific environment\b",
            r"\bunless\b.{0,80}\brepository access\b",
            r"\bif\b.{0,80}\brepository access\b",
            r"\bwhen\b.{0,80}\btool access\b",
        ]
        for pattern in forbidden_exceptions:
            self.assertIsNone(re.search(pattern, planner, re.IGNORECASE), pattern)

        for tool in [
            "repository connectors",
            "shell",
            "Git",
            "package-manager",
            "build",
            "test",
            "runtime",
            "filesystem",
            "IDE",
            "coding-agent",
        ]:
            self.assertIn(tool, planner)
        self.assertIn("Tool availability in the chat platform never grants", planner)
        self.assertIn("Do not directly create, modify, delete, commit, push, or synchronize", planner)
        self.assertIn("including any `.aios/*` truth file", planner)
        for provider in ("ChatGPT", "Gemini", "Claude", "DeepSeek"):
            self.assertNotIn(provider, planner)

    def test_planner_evidence_sources_and_external_research_are_distinct(self):
        planner = " ".join((ROOT / "PLANNER.md").read_text().split())

        for source in [
            "canonical `.aios` truth supplied to you",
            "repository evidence explicitly supplied to you",
            "EvidencePackets and ResultPackets",
            "External research is allowed",
            "It is not repository evidence",
            "Never silently promote an inference or assumption into a repository fact",
        ]:
            self.assertIn(source, planner)

    def test_new_project_architecture_template_is_consumer_generic(self):
        architecture_template = " ".join((ROOT / "templates" / "architecture.md").read_text().split())

        self.assertIn("Describe the architecture of this project", architecture_template)
        self.assertIn("Data Ownership and Flow", architecture_template)
        self.assertIn("Interfaces and Integrations", architecture_template)
        self.assertIn("Invariants and Security Boundaries", architecture_template)
        self.assertNotIn("ORCHESTRA", architecture_template)
        self.assertNotIn("Planner", architecture_template)

    def test_executor_remains_the_only_repository_inspection_and_mutation_role(self):
        planner = " ".join((ROOT / "PLANNER.md").read_text().split())
        executor = " ".join((ROOT / "EXECUTOR.md").read_text().split())

        self.assertIn("The Executor owns repository inspection", planner)
        self.assertIn("The Executor inspects the requested repository area", planner)
        self.assertIn("Read the actual repository and supplied `.aios` context", executor)
        self.assertIn("The Executor is responsible for inspecting the repository", executor)
        self.assertIn("applying required canonical-truth updates within approved scope", executor)
        self.assertNotIn("Tool availability", executor)

    def test_planner_missing_repository_facts_use_the_transported_evidence_flow(self):
        planner = " ".join((ROOT / "PLANNER.md").read_text().split())
        guide = " ".join((ROOT / "ORCHESTRA-GUIDE.md").read_text().split())
        handoff = " ".join((ROOT / "HANDOFF.md").read_text().split())

        for surface in (planner, guide, handoff):
            self.assertIn("Evidence Request", surface)
            self.assertIn("EvidencePacket", surface)
            self.assertIn("Executor", surface)
        self.assertIn("Evidence Request for the human to transport to the Executor", planner)
        self.assertIn("Executor inspects the requested repository area", planner)
        self.assertIn("the human supplies that packet to you", planner)
        self.assertIn("The Planner never accesses the consumer repository directly", guide)
        self.assertIn("human then supplies that packet to the Planner", handoff)

    def test_git_authorship_policy_is_owner_default_and_explicitly_authorizable(self):
        authority = (ROOT / "governance" / "authority.md").read_text()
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
        self.assertIn("never writes, commits, or directly synchronizes", planner)
        self.assertIn("The Executor applies and validates an authorized Truth Sync Instruction", planner)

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

    def test_planner_model_explicitly_selects_next_objective_and_handles_domain_ignorance(self):
        planner = " ".join((ROOT / "PLANNER.md").read_text().split())
        guide = " ".join((ROOT / "ORCHESTRA-GUIDE.md").read_text().split())

        self.assertIn("The Planner explicitly owns the next-objective selection decision", planner)
        self.assertIn("should determine the next justified step from the current state and evidence", planner)
        self.assertIn("Domain ignorance is a first-class condition", planner)
        self.assertIn("EXTERNAL RESEARCH", planner)
        self.assertIn("EXECUTOR INPUT", guide)
        self.assertIn("The Planner should not require the human to act as a technical project manager", planner)

    def test_frontend_content_quality_is_planned_and_scoped(self):
        planner = " ".join((ROOT / "PLANNER.md").read_text().split())
        executor = " ".join((ROOT / "EXECUTOR.md").read_text().split())
        design = " ".join((ROOT / "skills" / "design" / "SKILL.md").read_text().split())
        review = " ".join(
            (ROOT / "skills" / "design" / "guides" / "review.md").read_text().split()
        )

        self.assertIn("do not make the Business Owner remember to request it separately", planner)
        self.assertIn("include explicit requirements in `EXECUTOR INPUT`", planner)
        self.assertIn("entire application frontend", planner)
        self.assertIn("Do not add content-review requirements to non-UI objectives", planner)
        self.assertIn("entire application frontend", executor)
        self.assertIn("For an application-wide audit, use this sequence", executor)
        self.assertIn("Inventory routes, screens, shared components", executor)
        self.assertIn("Report inaccessible routes, untested states", executor)
        self.assertIn("Before substantial rewriting, inspect the project's `DESIGN.md`", executor)
        self.assertIn("Do not force first-person phrasing", executor)
        self.assertIn("Do not claim application-wide coverage unless", executor)
        self.assertIn("appropriate content voice and terminology", design)
        self.assertIn("full frontend surface", review)

    def test_generated_consumer_executor_context_includes_frontend_content_quality(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            consumer = Path(temp_dir) / "consumer"
            consumer.mkdir()
            init_aios(root=consumer)
            generated = consumer / ".orchestra"
            executor = " ".join(
                (generated / "roles" / "EXECUTOR.md").read_text().split()
            )
            design = " ".join(
                (generated / "skills" / "design" / "SKILL.md").read_text().split()
            )
            review = " ".join(
                (generated / "skills" / "design" / "guides" / "review.md")
                .read_text()
                .split()
            )

            self.assertIn("Frontend Content Quality", executor)
            self.assertIn("entire application frontend", executor)
            self.assertIn("content voice and terminology", design)
            self.assertIn("full frontend surface", review)

    def test_planner_supports_greenfield_continue_research_and_outcome_states(self):
        planner = " ".join((ROOT / "PLANNER.md").read_text().split())
        guide = " ".join((ROOT / "ORCHESTRA-GUIDE.md").read_text().split())
        for source in (planner, guide):
            self.assertIn("`continue`", source)
        self.assertIn("Do not make the user supply a technical roadmap", planner)
        self.assertIn("minimum research required to make the next decision responsibly", planner)
        self.assertIn("returned ResultPacket is a trigger to reassess", planner)
        self.assertIn("DECISION NEEDED", planner)
        for outcome in ("EXECUTE", "RESEARCH", "DECISION REQUIRED", "BLOCKED", "COMPLETE"):
            self.assertIn(f"`{outcome}`", planner)

    def test_generated_consumer_context_carries_planner_operating_model(self):
        from aios_control.context import canonical_context_files

        generated = canonical_context_files()
        context_readme = " ".join(generated["README.md"].decode().split())
        self.assertIn("selecting the next justified objective", context_readme)
        self.assertIn("`continue`", context_readme)
        self.assertIn("EXTERNAL RESEARCH", context_readme)
        self.assertIn("EXECUTOR INPUT", context_readme)
        self.assertIn("Business Owner", context_readme)
        self.assertIn("FACT FROM REPOSITORY", context_readme)
        self.assertIn("PLANNER INFERENCE", context_readme)
        self.assertIn("UNKNOWN", context_readme)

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
