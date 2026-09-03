import subprocess
import sys
import unittest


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


if __name__ == "__main__":
    unittest.main()
