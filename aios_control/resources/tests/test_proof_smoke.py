import subprocess
import sys
import unittest
from pathlib import Path


class InstalledProofSmokeTest(unittest.TestCase):
    def test_cli_version_and_help_are_available(self):
        version = subprocess.run(
            [sys.executable, "-m", "aios_control", "--version"],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("ORCHESTRA ", version.stdout)

        help_text = subprocess.run(
            [sys.executable, "-m", "aios_control", "--help"],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("prove", help_text.stdout)

    def test_package_resources_are_present_for_distribution(self):
        root = Path(__file__).resolve().parents[1]
        source_root = root.parent.parent
        if (source_root / "skills").is_dir() and (source_root / "templates").is_dir():
            root = source_root
        self.assertTrue((root / "docs" / "ORCHESTRA-GUIDE.md").is_file())
        self.assertTrue((root / "skills" / "scope" / "SKILL.md").is_file())
        self.assertTrue((root / "templates" / "vision.md").is_file())
        self.assertTrue((root / "tests" / "test_proof_smoke.py").is_file())


if __name__ == "__main__":
    unittest.main()
