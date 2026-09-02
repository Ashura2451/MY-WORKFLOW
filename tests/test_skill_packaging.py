import re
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
            "aios-governance",
            "aios-audit",
            "aios-convergence",
            "aios-handoff",
            "aios-remediation",
        ]:
            self._read_skill(name)

    def test_skill_metadata_requires_valid_frontmatter(self):
        for name in ["scope", "develop", "debug"]:
            frontmatter, _ = self._read_skill(name)
            self.assertIn("name: " + name, frontmatter)
            self.assertIn("description:", frontmatter)


if __name__ == "__main__":
    unittest.main()
