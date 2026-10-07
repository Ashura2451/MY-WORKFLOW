import os
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from aios_control.init import (
    init_aios,
    installed_docs_root,
    installed_skill_root,
    sync_orchestra_context,
)
from aios_control.capabilities import CapabilityStatus, ExecutionPacket
from aios_control.contracts import Objective
from aios_control.context import canonical_context_files
from aios_control.executor import ReferenceExecutor, successful_result
from aios_control.init import _bundle_template_root
from aios_control.loop import fresh_truth, run_control_loop
from aios_control.repo import observe_repository

ROOT_BEGIN = b"<!-- ORCHESTRA:BEGIN -->"
ROOT_END = b"<!-- ORCHESTRA:END -->"
ROOT = Path(__file__).resolve().parents[1]


class TestInit(unittest.TestCase):
    def assert_uninitialized_truth_template(self, path):
        text = path.read_text(encoding="utf-8")
        self.assertIn("Initialization status: UNINITIALIZED TEMPLATE", text)
        self.assertIn("not authoritative project truth", text)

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
            self.assertTrue((repo / ".orchestra" / "manifest.json").is_file())
            self.assertTrue((repo / ".orchestra" / "skills" / "design" / "SKILL.md").is_file())
            self.assertTrue((repo / ".orchestra" / "roles" / "EXECUTOR.md").is_file())
            self.assertTrue((repo / ".orchestra" / "protocols" / "packets.md").is_file())
            self.assertTrue((repo / ".orchestra" / "contracts" / "task_contract.md").is_file())
            self.assertFalse((repo / ".orchestra" / "templates" / "vision.md").exists())
            self.assertFalse((repo / ".orchestra" / "templates" / "architecture.md").exists())
            self.assertFalse((repo / ".orchestra" / "templates").exists())
            self.assertTrue((repo / "AGENTS.md").is_file())
            entrypoint = (repo / "AGENTS.md").read_bytes()
            self.assertEqual(entrypoint.count(ROOT_BEGIN), 1)
            self.assertEqual(entrypoint.count(ROOT_END), 1)
            self.assertIn(b".orchestra/AGENTS.md", entrypoint)
            self.assertFalse((repo / ".orchestra" / "aios_control").exists())
            self.assertFalse((repo / ".orchestra" / "tests").exists())
            self.assertFalse((repo / ".orchestra" / "scripts").exists())
            manifest = json.loads((repo / ".orchestra" / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["format"], "orchestra-project-context")
            self.assertEqual(manifest["context_schema_version"], 1)
            self.assertTrue(manifest["source_revision"])
            self.assertTrue(manifest["capability_registry_sha256"])
            self.assertNotIn("templates/vision.md", manifest["source_files"])
            self.assertNotIn("templates/architecture.md", manifest["source_files"])
            self.assert_uninitialized_truth_template(repo / ".aios" / "vision.md")
            self.assert_uninitialized_truth_template(repo / ".aios" / "architecture.md")

    def test_init_truth_scaffolding_is_project_generic_and_repo_truth_is_partial(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer-project"
            repo.mkdir()
            init_aios(root=repo)

            vision = (repo / ".aios" / "vision.md").read_text(encoding="utf-8")
            architecture = (repo / ".aios" / "architecture.md").read_text(encoding="utf-8")
            repository_truth = (repo / ".aios" / "repo_truth.md").read_text(encoding="utf-8")
            snapshot = observe_repository(repo)

            self.assertNotIn("ORCHESTRA", vision)
            self.assertNotIn("ORCHESTRA", architecture)
            self.assertNotIn("ORCHESTRA", repository_truth)
            self.assertNotIn("EXECUTION PACKET", architecture)
            self.assertIn("Initialization status: PARTIAL OBSERVATION", repository_truth)
            self.assertIn("project semantics", repository_truth)
            self.assertIn(f"- Layout signature: `{snapshot.layout_signature}`", repository_truth)
            self.assertEqual(snapshot.project_truth_state, "Uninitialized")
            self.assertEqual(
                snapshot.truth_artifact_states,
                {
                    "vision": "uninitialized",
                    "architecture": "uninitialized",
                    "repo_truth": "partial",
                },
            )

    def test_template_loader_matches_canonical_sources(self):
        loaded_templates = _bundle_template_root()
        for name in ("vision.md", "architecture.md", "repo_truth.md"):
            with self.subTest(template=name):
                self.assertEqual(
                    (loaded_templates / name).read_bytes(),
                    (ROOT / "templates" / name).read_bytes(),
                )

    def test_existing_files_preserved(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo2"
            repo.mkdir()
            aios = repo / ".aios"
            aios.mkdir()
            (aios / "vision.md").write_text("existing")
            created, skipped = init_aios(root=repo)
            self.assertEqual((aios / "vision.md").read_text(), "existing")

    def test_project_truth_state_distinguishes_unknown_partial_and_established(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer-truth-state"
            repo.mkdir()
            self.assertEqual(observe_repository(repo).project_truth_state, "Unknown")

            (repo / ".aios").mkdir()
            for name in ("vision.md", "architecture.md", "repo_truth.md"):
                (repo / ".aios" / name).write_text("", encoding="utf-8")
            self.assertEqual(observe_repository(repo).project_truth_state, "Unknown")

            (repo / ".aios" / "vision.md").write_text(
                "# Project vision\n\nMission: help project users.\n",
                encoding="utf-8",
            )
            self.assertEqual(observe_repository(repo).project_truth_state, "Partial")

            init_aios(root=repo)
            self.assertEqual(observe_repository(repo).project_truth_state, "Partial")

            for name, content in (
                ("vision.md", "# Project vision\n\nMission: help project users.\n"),
                ("architecture.md", "# Project architecture\n\nThe service owns project data.\n"),
                ("repo_truth.md", "# Observed repository facts\n\nInspected source tree.\n"),
            ):
                (repo / ".aios" / name).write_text(content, encoding="utf-8")
            self.assertEqual(observe_repository(repo).project_truth_state, "Established")

    def test_existing_repo_truth_preserved_and_missing_truth_is_marked_uninitialized(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer-existing-truth"
            repo.mkdir()
            aios = repo / ".aios"
            aios.mkdir()
            repo_truth = b"# Repository Truth\n\nProject-specific tracked truth.\n"
            (aios / "repo_truth.md").write_bytes(repo_truth)

            created, skipped = init_aios(root=repo)
            sync_result = sync_orchestra_context(repo)

            self.assertEqual((aios / "repo_truth.md").read_bytes(), repo_truth)
            self.assert_uninitialized_truth_template(aios / "vision.md")
            self.assert_uninitialized_truth_template(aios / "architecture.md")
            self.assertEqual(sync_result.status, "current")

    def test_existing_user_authored_vision_and_architecture_are_preserved_byte_for_byte(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer-authored-truth"
            repo.mkdir()
            aios = repo / ".aios"
            aios.mkdir()
            vision = b"# Vision\n\nUser-owned business truth.\n"
            architecture = b"# Architecture\n\nUser-owned architecture truth.\n"
            (aios / "vision.md").write_bytes(vision)
            (aios / "architecture.md").write_bytes(architecture)

            init_aios(root=repo)
            init_aios(root=repo)
            sync_orchestra_context(repo)

            self.assertEqual((aios / "vision.md").read_bytes(), vision)
            self.assertEqual((aios / "architecture.md").read_bytes(), architecture)
            self.assertTrue((aios / "repo_truth.md").is_file())

    def test_partial_aios_state_is_completed_without_overwriting_user_truth(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer-partial-truth"
            repo.mkdir()
            aios = repo / ".aios"
            aios.mkdir()
            vision = b"# Vision\n\nSpecific user-authored vision.\n"
            (aios / "vision.md").write_bytes(vision)

            init_aios(root=repo)
            init_aios(root=repo)

            self.assertEqual((aios / "vision.md").read_bytes(), vision)
            self.assert_uninitialized_truth_template(aios / "architecture.md")
            self.assertTrue((aios / "repo_truth.md").is_file())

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

    def test_init_materializes_full_skills_locally(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo6"
            repo.mkdir()
            created, skipped = init_aios(root=repo)
            self.assertFalse((repo / "skills").exists())
            self.assertTrue((installed_skill_root() / "scope" / "SKILL.md").is_file())
            local_skills = repo / ".orchestra" / "skills"
            self.assertTrue((local_skills / "scope" / "SKILL.md").is_file())
            self.assertTrue((local_skills / "design" / "guides" / "review.md").is_file())
            self.assertTrue((local_skills / "develop" / "ui-guide.md").is_file())
            for source in installed_skill_root().rglob("*"):
                if source.is_file():
                    relative = source.relative_to(installed_skill_root())
                    self.assertEqual((local_skills / relative).read_bytes(), source.read_bytes())

    def test_generated_context_matches_canonical_source_and_excludes_runtime_artifacts(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer"
            repo.mkdir()
            init_aios(root=repo)

            self.assertFalse(any(path.startswith("templates/") for path in canonical_context_files()))
            for relative, content in canonical_context_files().items():
                destination = repo / "AGENTS.md" if relative == "@root/AGENTS.md" else repo / ".orchestra" / relative
                self.assertEqual(destination.read_bytes(), content, relative)

            generated_paths = [path.relative_to(repo / ".orchestra") for path in (repo / ".orchestra").rglob("*")]
            forbidden_names = {"aios_control", "tests", "setup.py", ".env", ".venv", "venv", "__pycache__"}
            for path in generated_paths:
                self.assertNotIn(path.name, forbidden_names, str(path))
                self.assertNotEqual(path.suffix, ".pyc", str(path))

    def test_generated_generic_skills_do_not_leak_provider_execution_defaults(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "provider-neutral-consumer"
            repo.mkdir()
            init_aios(root=repo)

            context_root = repo / ".orchestra"
            forbidden_generic_phrases = [
                "Co-Authored-By: Claude",
                "plus thin CLAUDE.md pointers",
                "write root `AGENTS.md` + its `CLAUDE.md` pointer",
                "write root AGENTS.md + CLAUDE.md pointer",
                "Also create the sibling **`<area>/CLAUDE.md` pointer**",
                "Different Claude model, automatically",
                "ANTHROPIC_MODEL",
                ".claude/settings",
                "contrasting Claude reviewer",
                "contrasting Claude model",
            ]
            for path in context_root.rglob("*"):
                if not path.is_file():
                    continue
                relative = path.relative_to(context_root)
                if "/agents/" in f"/{relative.as_posix()}":
                    continue
                text = path.read_text(encoding="utf-8")
                for phrase in forbidden_generic_phrases:
                    self.assertNotIn(phrase, text, str(relative))

            self.assertTrue((context_root / "skills" / "develop" / "agents" / "openai.yaml").is_file())

    def test_init_does_not_create_generic_design_contract(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo7"
            repo.mkdir()
            init_aios(root=repo)
            self.assertFalse((repo / "DESIGN.md").exists())

    def test_init_does_not_copy_runtime_or_maintainer_files(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo-framework-boundary"
            repo.mkdir()
            init_aios(root=repo)
            for relative in [".orchestra/aios_control", ".orchestra/tests", ".orchestra/setup.py", ".orchestra/scripts"]:
                self.assertFalse((repo / relative).exists(), relative)

    def test_canonical_skill_source_is_available_for_generation(self):
        self.assertTrue((installed_skill_root() / "aios-handoff" / "SKILL.md").is_file())

    def test_design_skill_is_detail_beneath_canonical_registry(self):
        design = installed_skill_root() / "design" / "SKILL.md"
        self.assertTrue(design.is_file())
        content = design.read_text(encoding="utf-8")
        self.assertIn("canonical `design` capability", content)
        self.assertIn("not a second capability definition", content)

    def test_installed_docs_are_available(self):
        for name in ["ORCHESTRA-GUIDE.md", "PLANNER.md", "EXECUTOR.md", "HANDOFF.md"]:
            self.assertTrue((installed_docs_root() / name).is_file(), name)

    def test_installed_planner_document_matches_canonical_source(self):
        canonical = ROOT / "PLANNER.md"
        distributed = installed_docs_root() / "PLANNER.md"
        self.assertEqual(distributed.read_bytes(), canonical.read_bytes())
        planner = " ".join(distributed.read_text(encoding="utf-8").split())
        self.assertIn("Every `EXECUTOR INPUT` must explicitly direct the Executor", planner)
        self.assertIn("generated `.orchestra/` execution context before and during execution", planner)
        self.assertIn("Do not assume the Executor will infer this", planner)
        self.assertIn("relevant contract, protocol, and skill materials", planner)
        self.assertIn("blindly enumerate or read the entire directory", planner)
        self.assertIn("not project truth", planner)
        self.assertIn("`.aios/` remains the project-truth boundary", planner)
        self.assertIn("REQUIRED ORCHESTRA CONTEXT", planner)
        self.assertIn("do not list or require unrelated files", planner)

        with tempfile.TemporaryDirectory() as td:
            consumer = Path(td) / "consumer"
            consumer.mkdir()
            init_aios(root=consumer)
            self.assertIn(b".orchestra/AGENTS.md", (consumer / "AGENTS.md").read_bytes())
            for relative in (
                ".orchestra/AGENTS.md",
                ".orchestra/roles/EXECUTOR.md",
                ".orchestra/contracts/task_contract.md",
                ".orchestra/protocols/packets.md",
                ".orchestra/skills/scope/SKILL.md",
            ):
                self.assertTrue((consumer / relative).is_file(), relative)

    def test_project_context_does_not_generate_a_second_planner_contract(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer"
            repo.mkdir()
            init_aios(root=repo)

            generated = canonical_context_files()
            self.assertFalse(any(Path(path).name.lower() == "planner.md" for path in generated))
            self.assertFalse((repo / ".orchestra" / "roles" / "PLANNER.md").exists())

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

    def test_sync_updates_unchanged_generated_files_and_preserves_local_edits(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer"
            repo.mkdir()
            first = {
                "skills/design/SKILL.md": b"design v1\n",
                "roles/EXECUTOR.md": b"executor v1\n",
            }
            initial = sync_orchestra_context(repo, source_files=first)
            self.assertEqual(initial.status, "created")
            design = repo / ".orchestra/skills/design/SKILL.md"
            executor = repo / ".orchestra/roles/EXECUTOR.md"
            design.write_bytes(b"user edit\n")

            second = sync_orchestra_context(
                repo,
                source_files={
                    "skills/design/SKILL.md": b"design v2\n",
                    "roles/EXECUTOR.md": b"executor v2\n",
                    "protocols/new.md": b"new protocol\n",
                },
            )

            self.assertEqual(design.read_bytes(), b"user edit\n")
            self.assertEqual(executor.read_bytes(), b"executor v2\n")
            self.assertEqual((repo / ".orchestra/protocols/new.md").read_bytes(), b"new protocol\n")
            self.assertIn("skills/design/SKILL.md", second.conflicts)
            self.assertEqual(second.status, "conflicts")

    def test_sync_restores_missing_context_file_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer"
            repo.mkdir()
            source = {"skills/design/SKILL.md": b"design\n"}
            sync_orchestra_context(repo, source_files=source)
            target = repo / ".orchestra/skills/design/SKILL.md"
            target.unlink()

            restored = sync_orchestra_context(repo, source_files=source)
            unchanged = sync_orchestra_context(repo, source_files=source)

            self.assertEqual(target.read_bytes(), b"design\n")
            self.assertIn("skills/design/SKILL.md", restored.created)
            self.assertEqual(unchanged.status, "current")

    def test_sync_removes_obsolete_unmodified_truth_templates_from_context(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer-old-context"
            repo.mkdir()
            old_source = {
                "roles/EXECUTOR.md": b"executor\n",
                "templates/vision.md": b"old generated vision template\n",
                "templates/architecture.md": b"old generated architecture template\n",
                "templates/repo_truth.md": b"old generated repo truth template\n",
            }
            sync_orchestra_context(repo, source_files=old_source)

            result = sync_orchestra_context(repo, source_files={"roles/EXECUTOR.md": b"executor\n"})
            again = sync_orchestra_context(repo, source_files={"roles/EXECUTOR.md": b"executor\n"})
            manifest = json.loads((repo / ".orchestra" / "manifest.json").read_text(encoding="utf-8"))

            self.assertEqual(result.status, "updated")
            self.assertIn("templates/vision.md", result.removed)
            self.assertIn("templates/architecture.md", result.removed)
            self.assertIn("templates/repo_truth.md", result.removed)
            self.assertFalse((repo / ".orchestra/templates/vision.md").exists())
            self.assertFalse((repo / ".orchestra/templates/architecture.md").exists())
            self.assertFalse((repo / ".orchestra/templates/repo_truth.md").exists())
            self.assertFalse((repo / ".orchestra/templates").exists())
            self.assertNotIn("templates/vision.md", manifest["source_files"])
            self.assertNotIn("templates/architecture.md", manifest["source_files"])
            self.assertNotIn("templates/repo_truth.md", manifest["source_files"])
            self.assertEqual(again.status, "current")

    def test_sync_reports_conflict_for_modified_obsolete_truth_template(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer-modified-old-context"
            repo.mkdir()
            old_source = {
                "roles/EXECUTOR.md": b"executor\n",
                "templates/vision.md": b"old generated vision template\n",
                "templates/architecture.md": b"old generated architecture template\n",
                "templates/repo_truth.md": b"old generated repo truth template\n",
            }
            sync_orchestra_context(repo, source_files=old_source)
            modified = repo / ".orchestra/templates/vision.md"
            modified.write_bytes(b"user modified obsolete template\n")

            result = sync_orchestra_context(repo, source_files={"roles/EXECUTOR.md": b"executor\n"})

            self.assertEqual(result.status, "conflicts")
            self.assertIn("templates/vision.md", result.conflicts)
            self.assertIn("templates/architecture.md", result.removed)
            self.assertIn("templates/repo_truth.md", result.removed)
            self.assertEqual(modified.read_bytes(), b"user modified obsolete template\n")
            self.assertFalse((repo / ".orchestra/templates/architecture.md").exists())
            self.assertFalse((repo / ".orchestra/templates/repo_truth.md").exists())

    def test_orchestra_sync_does_not_touch_project_truth_files(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer-truth-protection"
            repo.mkdir()
            init_aios(root=repo)
            truth_files = [
                repo / ".aios/vision.md",
                repo / ".aios/architecture.md",
                repo / ".aios/repo_truth.md",
            ]
            before = {path: path.read_bytes() for path in truth_files}

            result = sync_orchestra_context(repo)

            self.assertEqual(result.status, "current")
            self.assertEqual({path: path.read_bytes() for path in truth_files}, before)

    def test_sync_detects_manifest_modification_without_overwriting_it(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer"
            repo.mkdir()
            sync_orchestra_context(repo, source_files={"roles/EXECUTOR.md": b"executor\n"})
            manifest = repo / ".orchestra/manifest.json"
            modified = json.loads(manifest.read_text(encoding="utf-8"))
            modified["orchestra_version"] = "user-edited"
            manifest.write_text(json.dumps(modified), encoding="utf-8")
            before = manifest.read_bytes()

            with self.assertRaisesRegex(ValueError, "locally modified"):
                sync_orchestra_context(repo, source_files={"roles/EXECUTOR.md": b"executor v2\n"})

            self.assertEqual(manifest.read_bytes(), before)
            self.assertEqual((repo / ".orchestra/roles/EXECUTOR.md").read_bytes(), b"executor\n")

    def test_init_adds_entrypoint_to_user_agents_and_preserves_truth(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer"
            repo.mkdir()
            agents = repo / "AGENTS.md"
            user_content = b"User-authored executor guidance.\n"
            agents.write_bytes(user_content)

            created, skipped = init_aios(root=repo)

            initialized = agents.read_bytes()
            expected_block = canonical_context_files()["@root/AGENTS.md"]
            self.assertTrue(initialized.startswith(user_content))
            self.assertEqual(initialized.count(ROOT_BEGIN), 1)
            self.assertEqual(initialized.count(ROOT_END), 1)
            self.assertIn(expected_block, initialized)
            self.assertTrue((repo / ".orchestra/roles/EXECUTOR.md").is_file())
            truth_before = (repo / ".aios/vision.md").read_bytes()

            init_aios(root=repo)
            sync_orchestra_context(repo)

            self.assertEqual(agents.read_bytes(), initialized)
            self.assertEqual((repo / ".aios/vision.md").read_bytes(), truth_before)

    def test_existing_orchestra_section_is_updated_in_place(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer"
            repo.mkdir()
            prefix = b"# User instructions\nKeep these bytes.\n"
            suffix = b"\n## Local notes\nDo not change.\n"
            agents = repo / "AGENTS.md"
            agents.write_bytes(prefix + ROOT_BEGIN + b"\nold section\n" + ROOT_END + suffix)

            init_aios(root=repo)

            result = agents.read_bytes()
            expected_block = canonical_context_files()["@root/AGENTS.md"]
            self.assertTrue(result.startswith(prefix + expected_block))
            self.assertTrue(result.endswith(suffix))
            self.assertEqual(result.count(ROOT_BEGIN), 1)
            self.assertEqual(result.count(ROOT_END), 1)

    def test_sync_preserves_user_edits_outside_managed_section(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer"
            repo.mkdir()
            agents = repo / "AGENTS.md"
            agents.write_bytes(b"# User guidance\n")
            init_aios(root=repo)

            managed = canonical_context_files()["@root/AGENTS.md"]
            prefix = b"# User guidance updated by the project\n"
            suffix = b"\nUser-owned footer.\n"
            agents.write_bytes(prefix + managed + suffix)
            truth_before = (repo / ".aios/vision.md").read_bytes()

            result = sync_orchestra_context(repo)

            content = agents.read_bytes()
            self.assertEqual(content, prefix + managed + suffix)
            self.assertEqual(result.status, "current")
            self.assertEqual((repo / ".aios/vision.md").read_bytes(), truth_before)

    def test_sync_refreshes_edits_inside_managed_section(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer"
            repo.mkdir()
            agents = repo / "AGENTS.md"
            user_content = b"# User guidance\n"
            agents.write_bytes(user_content)
            init_aios(root=repo)

            managed = canonical_context_files()["@root/AGENTS.md"]
            agents.write_bytes(user_content + ROOT_BEGIN + b"\nhand-edited managed text\n" + ROOT_END + b"\n")
            truth_before = (repo / ".aios/vision.md").read_bytes()

            result = sync_orchestra_context(repo)

            self.assertEqual(agents.read_bytes(), user_content + managed + b"\n")
            self.assertEqual(result.status, "updated")
            self.assertEqual((repo / ".aios/vision.md").read_bytes(), truth_before)

    def test_sync_reports_malformed_or_missing_markers_without_modifying_agents(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer"
            repo.mkdir()
            agents = repo / "AGENTS.md"
            agents.write_bytes(b"# User rules\n<!-- ORCHESTRA:BEGIN -->\nunfinished\n")

            created, skipped = init_aios(root=repo)
            malformed = agents.read_bytes()
            truth_before = (repo / ".aios/vision.md").read_bytes()
            result = sync_orchestra_context(repo)

            self.assertTrue((repo / ".orchestra/skills/design/SKILL.md").is_file())
            self.assertEqual(agents.read_bytes(), malformed)
            self.assertIn("Executor discovery not established:", "\n".join(skipped))
            self.assertIn(ROOT_BEGIN.decode(), result.entrypoint_action or "")
            self.assertIn("@root/AGENTS.md", result.conflicts)
            self.assertEqual((repo / ".aios/vision.md").read_bytes(), truth_before)

    def test_sync_reports_removed_markers_without_recreating_entrypoint(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer"
            repo.mkdir()
            init_aios(root=repo)
            agents = repo / "AGENTS.md"
            agents.write_bytes(b"User content after marker removal.\n")
            truth_before = (repo / ".aios/vision.md").read_bytes()

            result = sync_orchestra_context(repo)

            self.assertEqual(agents.read_bytes(), b"User content after marker removal.\n")
            self.assertIn("missing", result.entrypoint_issue or "")
            self.assertIn("@root/AGENTS.md", result.conflicts)
            self.assertEqual((repo / ".aios/vision.md").read_bytes(), truth_before)

    def test_init_leaves_non_regular_agents_untouched_but_materializes_context(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer"
            repo.mkdir()
            agents = repo / "AGENTS.md"
            agents.mkdir()

            created, skipped = init_aios(root=repo)

            self.assertTrue((repo / ".orchestra/README.md").is_file())
            self.assertTrue(agents.is_dir())
            self.assertIn("Executor discovery not established:", "\n".join(skipped))

    def test_fresh_consumer_executes_using_local_design_material(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "consumer"
            repo.mkdir()
            init_aios(root=repo)

            root_entrypoint = (repo / "AGENTS.md").read_text(encoding="utf-8")
            local_readme = (repo / ".orchestra/README.md").read_text(encoding="utf-8")
            executor_role = (repo / ".orchestra/roles/EXECUTOR.md").read_text(encoding="utf-8")
            self.assertIn(".orchestra/AGENTS.md", root_entrypoint)
            self.assertIn("only the full skill files and support", local_readme)
            self.assertIn("required capabilities", local_readme)
            self.assertIn("skill/support files named by the packet", executor_role)

            packet = ExecutionPacket(
                task_id="consumer-design",
                objective="Design a consumer settings flow",
                selected_capabilities=["design"],
            )
            design_delivery = next(
                item for item in packet.capability_deliveries if item.capability_name == "design"
            )
            local_references = [
                reference.removeprefix(".orchestra/")
                for reference in design_delivery.instruction.removeprefix(
                    "Read the full capability material: "
                ).rstrip(".").split(", ")
            ]
            loaded_material = {
                reference: (repo / ".orchestra" / reference).read_text(encoding="utf-8")
                for reference in local_references
            }
            self.assertIn("skills/design/SKILL.md", loaded_material)
            self.assertIn("canonical `design` capability", loaded_material["skills/design/SKILL.md"])
            self.assertTrue(all((repo / ".orchestra" / reference).is_file() for reference in local_references))
            self.assertFalse(any(reference.startswith("skills/develop/") for reference in loaded_material))

            class LocalContextExecutor(ReferenceExecutor):
                def start(self, packet):
                    self.received_packet = packet
                    for delivery in packet.capability_deliveries:
                        for reference in delivery.instruction.split(": ", 1)[-1].rstrip(".").split(", "):
                            local_path = repo / reference
                            if delivery.capability_name == "design":
                                self.assertion = local_path.is_file()
                                if not self.assertion:
                                    raise AssertionError(f"local capability file missing: {local_path}")
                    return super().start(packet)

            objective = Objective(
                id="consumer-design",
                statement="Design a consumer settings flow",
                kind="implementation",
                required_capability="design",
                impact="low",
                blast_radius="isolated",
                uncertainty="low",
                irreversibility="reversible",
                architectural_decision_state="Decided",
            )
            executor = LocalContextExecutor(
                [successful_result("consumer-design", ["DESIGN.md"], ["check", "verify"])]
            )

            outcome = run_control_loop(objective, fresh_truth(), executor)

            design = next(
                item
                for item in executor.received_packet.capability_deliveries
                if item.capability_name == "design"
            )
            self.assertEqual(outcome.status, "COMPLETE")
            self.assertTrue(executor.assertion)
            self.assertEqual(design.status, CapabilityStatus.ACKNOWLEDGED)
            self.assertTrue((repo / ".orchestra/AGENTS.md").is_file())


if __name__ == "__main__":
    unittest.main()
