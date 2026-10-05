import os
import subprocess
import sys
import tempfile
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
        self.assertIn("context-revision", result.stdout)
        self.assertIn("skills-path", result.stdout)
        self.assertIn("docs-path", result.stdout)
        self.assertIn("sync", result.stdout)

    def test_context_revision_reports_installed_context_digest(self):
        result = self.run_cli("context-revision")
        self.assertRegex(result.stdout.strip(), r"^[0-9a-f]{64}$")

    def test_docs_path_points_to_human_documentation(self):
        result = self.run_cli("docs-path")
        docs_root = Path(result.stdout.strip())
        self.assertTrue((docs_root / "ORCHESTRA-GUIDE.md").is_file())

    def test_init_guidance_uses_packet_boundary(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, "-m", "aios_control", "init"],
                cwd=directory,
                env={**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1])},
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertTrue((Path(directory) / ".orchestra" / "manifest.json").is_file())
            self.assertTrue((Path(directory) / ".orchestra" / "AGENTS.md").is_file())
            self.assertTrue((Path(directory) / "AGENTS.md").is_file())

        self.assertIn("Execution Packet", result.stdout)
        self.assertIn("Result Packet", result.stdout)
        self.assertIn("project-root AGENTS.md entrypoint", result.stdout)
        self.assertNotIn("Execution Brief", result.stdout)

    def test_sync_cli_reports_current_and_preserves_user_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            env = {**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1])}
            subprocess.run(
                [sys.executable, "-m", "aios_control", "init"],
                cwd=directory,
                env=env,
                capture_output=True,
                text=True,
                check=True,
            )
            local_skill = Path(directory) / ".orchestra/skills/design/SKILL.md"
            local_skill.write_text("local executor edit\n", encoding="utf-8")
            vision = Path(directory) / ".aios/vision.md"
            truth_before = vision.read_bytes()

            result = subprocess.run(
                [sys.executable, "-m", "aios_control", "sync"],
                cwd=directory,
                env=env,
                capture_output=True,
                text=True,
            )

            self.assertEqual(result.returncode, 1)
            self.assertIn("conflicts", result.stdout)
            self.assertEqual(local_skill.read_text(encoding="utf-8"), "local executor edit\n")
            self.assertEqual(vision.read_bytes(), truth_before)

    def test_existing_agents_init_and_sync_preserve_user_content(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            env = {**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1])}
            agents = project / "AGENTS.md"
            user_content = b"# Project instructions\nKeep this section.\n"
            agents.write_bytes(user_content)

            initialized = subprocess.run(
                [sys.executable, "-m", "aios_control", "init"],
                cwd=directory,
                env=env,
                capture_output=True,
                text=True,
                check=True,
            )
            managed = agents.read_bytes()
            self.assertTrue(managed.startswith(user_content))
            self.assertEqual(managed.count(b"<!-- ORCHESTRA:BEGIN -->"), 1)
            self.assertEqual(managed.count(b"<!-- ORCHESTRA:END -->"), 1)
            self.assertTrue((project / ".orchestra/AGENTS.md").is_file())

            edited_user_content = b"# Project instructions updated\nKeep this section.\n"
            agents.write_bytes(edited_user_content + managed[len(user_content) :])
            vision_before = (project / ".aios/vision.md").read_bytes()
            synced = subprocess.run(
                [sys.executable, "-m", "aios_control", "sync"],
                cwd=directory,
                env=env,
                capture_output=True,
                text=True,
                check=True,
            )

            self.assertIn("ORCHESTRA context: current", synced.stdout)
            self.assertEqual(agents.read_bytes(), edited_user_content + managed[len(user_content) :])
            self.assertEqual((project / ".aios/vision.md").read_bytes(), vision_before)
            self.assertIn("project-root AGENTS.md entrypoint", initialized.stdout)

    def test_init_reports_unavailable_entrypoint_and_preserves_context(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            (project / "AGENTS.md").mkdir()
            result = subprocess.run(
                [sys.executable, "-m", "aios_control", "init"],
                cwd=directory,
                env={**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1])},
                capture_output=True,
                text=True,
            )

            self.assertEqual(result.returncode, 1)
            self.assertIn("Executor discovery not established", result.stdout)
            self.assertIn("<!-- ORCHESTRA:BEGIN -->", result.stdout)
            self.assertIn("<!-- ORCHESTRA:END -->", result.stdout)
            self.assertTrue((project / ".orchestra/skills/design/SKILL.md").is_file())
            self.assertTrue((project / "AGENTS.md").is_dir())


if __name__ == "__main__":
    unittest.main()
