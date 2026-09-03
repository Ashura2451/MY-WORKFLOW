import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from aios_control.init import init_aios, installed_docs_root, installed_skill_root


class TestInit(unittest.TestCase):
    def test_init_creates_structure(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo"
            repo.mkdir()
            created, skipped = init_aios(root=repo)
            self.assertTrue((repo / ".aios").is_dir())
            self.assertTrue((repo / ".aios" / "vision.md").is_file())
            self.assertTrue((repo / ".aios" / "architecture.md").is_file())
            self.assertTrue((repo / ".aios" / "repo_truth.md").is_file())
            self.assertTrue((repo / ".aios" / "decisions").is_dir())
            self.assertTrue((repo / ".aios" / "evidence").is_dir())
            self.assertFalse((repo / "skills").exists())

    def test_existing_files_preserved(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo2"
            repo.mkdir()
            aios = repo / ".aios"
            aios.mkdir()
            (aios / "vision.md").write_text("existing")
            created, skipped = init_aios(root=repo)
            self.assertEqual((aios / "vision.md").read_text(), "existing")

    def test_partial_structure_completed(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo3"
            repo.mkdir()
            aios = repo / ".aios"
            aios.mkdir()
            (aios / "decisions").mkdir()
            created, skipped = init_aios(root=repo)
            self.assertTrue((aios / "evidence").is_dir())
            self.assertTrue((aios / "vision.md").is_file())

    def test_repo_truth_seeded(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo4"
            repo.mkdir()
            # create a git repo to allow observe_repository to detect commit
            subprocess.run(["git", "init", "-b", "main"], cwd=repo, check=True)
            (repo / "README.md").write_text("x")
            subprocess.run(["git", "add", "README.md"], cwd=repo, check=True)
            subprocess.run(["git", "commit", "-m", "init"], cwd=repo, check=True)
            created, skipped = init_aios(root=repo)
            self.assertTrue((repo / ".aios" / "repo_truth.md").is_file())

    def test_init_idempotent(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo5"
            repo.mkdir()
            created1, skipped1 = init_aios(root=repo)
            created2, skipped2 = init_aios(root=repo)
            self.assertEqual(created2, [])

    def test_init_keeps_workflow_skills_private(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo6"
            repo.mkdir()
            created, skipped = init_aios(root=repo)
            self.assertFalse((repo / "skills").exists())
            self.assertTrue((installed_skill_root() / "scope" / "SKILL.md").is_file())
            self.assertFalse(any(path.startswith("skills/") for path in created))

    def test_init_does_not_create_generic_design_contract(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo7"
            repo.mkdir()
            init_aios(root=repo)
            self.assertFalse((repo / "DESIGN.md").exists())

    def test_init_does_not_create_framework_files(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo-framework-boundary"
            repo.mkdir()
            init_aios(root=repo)
            for relative in ["skills", "master_planner_prompt.md", "setup.py", "scripts"]:
                self.assertFalse((repo / relative).exists(), relative)

    def test_private_skill_path_is_available(self):
        self.assertTrue((installed_skill_root() / "aios-handoff" / "SKILL.md").is_file())

    def test_installed_docs_are_available(self):
        for name in ["ORCHESTRA-GUIDE.md", "PLANNER.md", "EXECUTOR.md", "HANDOFF.md"]:
            self.assertTrue((installed_docs_root() / name).is_file(), name)

    def test_missing_canonical_template_fails_without_placeholder(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo8"
            templates = Path(td) / "templates"
            repo.mkdir()
            templates.mkdir()
            (templates / "vision.md").write_text("vision")
            with self.assertRaisesRegex(FileNotFoundError, "canonical template"):
                init_aios(root=repo, templates_root=templates)
            self.assertFalse((repo / ".aios" / "architecture.md").exists())


if __name__ == "__main__":
    unittest.main()
