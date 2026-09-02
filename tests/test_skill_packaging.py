import re
import subprocess
import unittest
from pathlib import Path


class TestSkillPackaging(unittest.TestCase):
    def _read_skill(self, name: str) -> tuple[str, str]:
        skill_path = Path(__file__).resolve().parents[1] / "skills" / name / "SKILL.md"
        self.assertTrue(skill_path.exists(), f"missing skill: {name}")
        content = skill_path.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\n"), f"missing frontmatter for {name}")
        match = re.match(r"---\n(.*?)\n---\n(.*)", content, re.S)
        self.assertIsNotNone(match, f"invalid frontmatter for {name}")
        return match.group(1), match.group(2)

    def test_core_skill_packages_exist(self):
        for name in [
            "scope",
            "audit",
            "architect",
            "develop",
            "check",
            "test",
            "debug",
            "document",
            "sync",
            "design",
            "aios-governance",
            "aios-audit",
            "aios-convergence",
            "aios-handoff",
            "aios-remediation",
        ]:
            self._read_skill(name)

    def test_skill_metadata_requires_valid_frontmatter(self):
        for name in ["scope", "develop", "debug", "design"]:
            frontmatter, _ = self._read_skill(name)
            self.assertIn("name: " + name, frontmatter)
            self.assertIn("description:", frontmatter)

    def test_workflow_skills_have_supporting_files(self):
        required = {
            "scope": ["SKILL.md", "modes/plan.md", "scope-template.md"],
            "audit": ["SKILL.md", "modes/greenfield.md", "patterns/clean-architecture.md"],
            "architect": ["SKILL.md", "agent-modes/feature.md", "spec-template.md"],
            "develop": ["SKILL.md", "flow/build.md", "ui-guide.md"],
            "check": ["SKILL.md", "modes/verify.md", "review-guide.md"],
            "test": ["SKILL.md", "modes/setup.md", "writing-guide.md"],
            "debug": ["SKILL.md"],
            "document": ["SKILL.md", "templates/pr.md", "templates/changelog.md"],
            "sync": ["SKILL.md"],
            "design": ["SKILL.md", "guides/research.md", "guides/review.md", "templates/design-template.md"],
        }
        for name, paths in required.items():
            base = Path(__file__).resolve().parents[1] / "skills" / name
            for relative in paths:
                self.assertTrue((base / relative).exists(), f"missing workflow support file for {name}: {relative}")

    def test_workflow_references_resolve(self):
        root = Path(__file__).resolve().parents[1]
        subprocess.run(["python3", "scripts/validate_skill_references.py"], cwd=root, check=True)


if __name__ == "__main__":
    unittest.main()
