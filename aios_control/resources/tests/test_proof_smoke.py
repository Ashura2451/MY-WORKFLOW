import subprocess
import sys
import unittest
from pathlib import Path


SOURCE_CHECKOUT = (Path(__file__).resolve().parents[3] / "pyproject.toml").is_file()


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
        self.assertIn("verify-install", help_text.stdout)
        self.assertIn("source checkout only", help_text.stdout)

    @unittest.skipIf(
        SOURCE_CHECKOUT,
        "installed-package proof scope is verified from a clean wheel installation",
    )
    def test_installed_prove_does_not_claim_full_suite(self):
        result = subprocess.run(
            [sys.executable, "-m", "aios_control", "prove"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("complete deterministic proof suite", result.stderr)
        self.assertIn("verify-install", result.stderr)
        self.assertIn("do not prove the full governance suite", result.stderr)

    def test_package_resources_are_present_for_distribution(self):
        root = Path(__file__).resolve().parents[1]
        self.assertTrue((root / "docs" / "ORCHESTRA-GUIDE.md").is_file())
        self.assertTrue((root / "skills" / "scope" / "SKILL.md").is_file())
        self.assertTrue((root / "templates" / "vision.md").is_file())
        self.assertTrue((root / "tests" / "test_proof_smoke.py").is_file())


if __name__ == "__main__":
    unittest.main()
