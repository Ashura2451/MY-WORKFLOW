import subprocess
import sys
import unittest
from pathlib import Path


class CliTest(unittest.TestCase):
    def run_cli(self, *arguments):
        return subprocess.run(
            [sys.executable, "-m", "aios_control", *arguments],
            capture_output=True,
            text=True,
            check=True,
        )

    def test_version_identifies_orchestra(self):
        result = self.run_cli("--version")
        self.assertRegex(result.stdout, r"^ORCHESTRA ")

    def test_help_explains_command_roles(self):
        result = self.run_cli("--help")
        self.assertIn("initialize a project", result.stdout)
        self.assertIn("[maintainer]", result.stdout)
        self.assertIn("skills-path", result.stdout)
        self.assertIn("docs-path", result.stdout)

    def test_docs_path_points_to_human_documentation(self):
        result = self.run_cli("docs-path")
        docs_root = Path(result.stdout.strip())
        self.assertTrue((docs_root / "ORCHESTRA-GUIDE.md").is_file())


if __name__ == "__main__":
    unittest.main()
