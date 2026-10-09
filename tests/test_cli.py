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
        self.assertIn("sync-repo-truth", result.stdout)
        self.assertIn("complete deterministic proof", result.stdout)
        self.assertIn("source checkout only", result.stdout)
        self.assertIn("verify-install", result.stdout)
        self.assertIn("installed-package smoke tests", result.stdout)
        self.assertIn("clean wheel install only", result.stdout)

    def test_verify_install_reports_smoke_scope_and_test_count(self):
        result = subprocess.run(
            [sys.executable, "-m", "aios_control", "verify-install"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("clean installed distribution", result.stderr)

    def test_repo_truth_sync_repairs_metadata_without_authorizing_architecture(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            aios = project / ".aios"
            aios.mkdir()
            vision = aios / "vision.md"
            architecture = aios / "architecture.md"
            vision.write_text("# Approved product intent\n", encoding="utf-8")
            architecture.write_text(
                "# Intended architecture\nUse PostgreSQL for persistence.\n",
                encoding="utf-8",
            )
            (project / "README.md").write_text(
                "Implementation note: this prototype uses SQLite.\n",
                encoding="utf-8",
            )
            subprocess.run(
                ["git", "init", "-b", "main"], cwd=project, check=True,
                capture_output=True, text=True,
            )
            subprocess.run(
                ["git", "config", "user.name", "ORCHESTRA Test"],
                cwd=project, check=True, capture_output=True, text=True,
            )
            subprocess.run(
                ["git", "config", "user.email", "orchestra-test@example.invalid"],
                cwd=project, check=True, capture_output=True, text=True,
            )
            subprocess.run(
                ["git", "add", "."], cwd=project, check=True,
                capture_output=True, text=True,
            )
            subprocess.run(
                ["git", "commit", "-m", "create conflicting evidence"],
                cwd=project, check=True, capture_output=True, text=True,
            )
            vision_before = vision.read_bytes()
            architecture_before = architecture.read_bytes()
            env = {**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1])}

            result = subprocess.run(
                [sys.executable, "-m", "aios_control", "sync-repo-truth"],
                cwd=project, env=env, capture_output=True, text=True,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("PARTIAL", (aios / "repo_truth.md").read_text(encoding="utf-8"))
            self.assertIn("ARCHITECTURE DECISION REQUIRED", result.stdout)
            self.assertIn("conformance were not established", result.stdout)
            self.assertIn("bounded Planner Evidence Request", result.stdout)
            self.assertEqual(vision.read_bytes(), vision_before)
            self.assertEqual(architecture.read_bytes(), architecture_before)

            from aios_control.policy import assess_truth
            from aios_control.repo import observe_repository

            snapshot = observe_repository(project)
            self.assertEqual(snapshot.recorded_commit, snapshot.commit)
            self.assertEqual(snapshot.recorded_layout_signature, snapshot.layout_signature)
            self.assertEqual(snapshot.project_truth_state, "Partial")
            self.assertEqual(assess_truth(snapshot), "Unknown")

    def test_repo_truth_sync_updates_stale_metadata_and_preserves_crlf(self):
        from aios_control.init import sync_repository_truth
        from aios_control.repo import observe_repository

        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            aios = project / ".aios"
            aios.mkdir()
            truth = aios / "repo_truth.md"
            truth.write_bytes(
                b"# Repository truth\r\n"
                b"Initialization status: PARTIAL OBSERVATION.\r\n"
                b"\r\n## Snapshot Metadata\r\n"
                b"- Commit: `stale-commit`\r\n"
                b"- Layout signature: `stale-layout`\r\n"
                b"\r\nKeep this observation.\r\n"
            )
            subprocess.run(
                ["git", "init", "-b", "main"], cwd=project, check=True,
                capture_output=True, text=True,
            )
            subprocess.run(
                ["git", "config", "user.name", "ORCHESTRA Test"],
                cwd=project, check=True, capture_output=True, text=True,
            )
            subprocess.run(
                ["git", "config", "user.email", "orchestra-test@example.invalid"],
                cwd=project, check=True, capture_output=True, text=True,
            )
            (project / "README.md").write_text("Observed layout.\n", encoding="utf-8")
            subprocess.run(
                ["git", "add", "."], cwd=project, check=True,
                capture_output=True, text=True,
            )
            subprocess.run(
                ["git", "commit", "-m", "seed stale metadata"],
                cwd=project, check=True, capture_output=True, text=True,
            )

            result = sync_repository_truth(project)

            updated = truth.read_bytes()
            snapshot = observe_repository(project)
            self.assertEqual(result.previous_commit, "stale-commit")
            self.assertEqual(result.previous_layout_signature, "stale-layout")
            self.assertEqual(snapshot.recorded_commit, snapshot.commit)
            self.assertEqual(snapshot.recorded_layout_signature, snapshot.layout_signature)
            self.assertIn(b"\r\n", updated)
            self.assertNotIn(b"\n", updated.replace(b"\r\n", b""))
            self.assertIn(b"Keep this observation.\r\n", updated)

    def test_repo_truth_sync_refuses_symlink_targets(self):
        from aios_control.init import sync_repository_truth

        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory) / "project"
            project.mkdir()
            aios = project / ".aios"
            aios.mkdir()
            external_truth = Path(directory) / "protected.md"
            external_truth.write_text("Do not modify.\n", encoding="utf-8")
            (aios / "repo_truth.md").symlink_to(external_truth)

            with self.assertRaisesRegex(ValueError, "through a symlink"):
                sync_repository_truth(project)

            self.assertEqual(external_truth.read_text(encoding="utf-8"), "Do not modify.\n")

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
