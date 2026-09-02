import tempfile
import shutil
from pathlib import Path

from aios_control.init import init_aios


def test_init_creates_structure(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    created, skipped = init_aios(root=repo)
    # expect .aios and required entries
    assert (repo / ".aios").is_dir()
    assert (repo / ".aios" / "vision.md").is_file()
    assert (repo / ".aios" / "architecture.md").is_file()
    assert (repo / ".aios" / "repo_truth.md").is_file()
    assert (repo / ".aios" / "decisions").is_dir()
    assert (repo / ".aios" / "evidence").is_dir()


def test_existing_files_preserved(tmp_path: Path):
    repo = tmp_path / "repo2"
    repo.mkdir()
    aios = repo / ".aios"
    aios.mkdir()
    (aios / "vision.md").write_text("existing")
    created, skipped = init_aios(root=repo)
    # vision.md should be skipped and not overwritten
    assert (aios / "vision.md").read_text() == "existing"


def test_partial_structure_completed(tmp_path: Path):
    repo = tmp_path / "repo3"
    repo.mkdir()
    aios = repo / ".aios"
    aios.mkdir()
    (aios / "decisions").mkdir()
    created, skipped = init_aios(root=repo)
    assert (aios / "evidence").is_dir()
    assert (aios / "vision.md").is_file()


def test_repo_truth_seeded(tmp_path: Path):
    repo = tmp_path / "repo4"
    repo.mkdir()
    # create a git repo to allow observe_repository to detect commit
    import subprocess

    subprocess.run(["git", "init", "-b", "main"], cwd=repo)
    (repo / "README.md").write_text("x")
    subprocess.run(["git", "add", "README.md"], cwd=repo)
    subprocess.run(["git", "commit", "-m", "init"], cwd=repo)
    created, skipped = init_aios(root=repo)
    assert (repo / ".aios" / "repo_truth.md").is_file()


def test_init_idempotent(tmp_path: Path):
    repo = tmp_path / "repo5"
    repo.mkdir()
    created1, skipped1 = init_aios(root=repo)
    created2, skipped2 = init_aios(root=repo)
    # second run should not recreate files
    assert created2 == []
