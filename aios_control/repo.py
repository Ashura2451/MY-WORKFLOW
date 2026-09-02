"""Observe repository reality for truth establishment.

This module inspects the working tree. It does not own canonical truth.
"""

from __future__ import annotations

import hashlib
import os
import subprocess
from pathlib import Path

from .contracts import TruthSnapshot

IGNORE_DIR_NAMES = {".git", ".history", "__pycache__", ".pytest_cache"}


def observe_repository(root: str | Path | None = None) -> TruthSnapshot:
    repo = Path(root or Path.cwd()).resolve()
    commit = _git_commit(repo)
    layout = _layout_signature(repo)
    recorded_commit, recorded_layout = _recorded_truth(repo / ".aios" / "repo_truth.md")
    is_pure_sync = False
    if recorded_commit and commit and recorded_commit != commit:
        is_pure_sync = _is_pure_sync(repo, recorded_commit, commit)

    return TruthSnapshot(
        commit=commit,
        layout_signature=layout,
        recorded_commit=recorded_commit,
        recorded_layout_signature=recorded_layout,
        vision_present=(repo / ".aios" / "vision.md").is_file(),
        architecture_present=(repo / ".aios" / "architecture.md").is_file(),
        repo_truth_present=(repo / ".aios" / "repo_truth.md").is_file(),
        is_pure_sync=is_pure_sync,
    )


def _git_commit(repo: Path) -> str | None:
    try:
        completed = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=repo,
            check=False,
            capture_output=True,
            text=True,
        )
    except OSError:
        return None
    if completed.returncode != 0:
        return None
    return completed.stdout.strip() or None


def _is_pure_sync(repo: Path, recorded: str, current: str) -> bool:
    try:
        completed = subprocess.run(
            ["git", "diff", "--name-only", recorded, current],
            cwd=repo,
            check=False,
            capture_output=True,
            text=True,
        )
    except OSError:
        return False
    if completed.returncode != 0:
        return False

    files = completed.stdout.strip().splitlines()
    if not files:
        return False

    for f in files:
        if (
            f not in {".aios/repo_truth.md", "SYSTEM_CHANGELOG.md"}
            and not f.startswith(".aios/evidence/")
            and not f.startswith(".aios/state/")
        ):
            return False
    return True


def _layout_signature(repo: Path) -> str:
    paths: list[str] = []
    for dirpath, dirnames, filenames in os.walk(repo):
        dirnames[:] = [name for name in dirnames if name not in IGNORE_DIR_NAMES]
        rel_dir = os.path.relpath(dirpath, repo)
        for name in filenames:
            rel = name if rel_dir == "." else f"{rel_dir}/{name}"
            if rel.startswith(".git/") or rel == ".git":
                continue
            paths.append(rel.replace("\\", "/"))
    digest = hashlib.sha256("\n".join(sorted(paths)).encode("utf-8")).hexdigest()
    return digest[:16]


def _recorded_truth(path: Path) -> tuple[str | None, str | None]:
    if not path.is_file():
        return None, None
    text = path.read_text(encoding="utf-8")
    commit = None
    layout = None
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("- Commit:"):
            commit = stripped.split(":", 1)[1].strip().strip("`")
            commit = commit.split()[0] if commit else None
        if stripped.startswith("- Layout signature:"):
            layout = stripped.split(":", 1)[1].strip().strip("`")
    return commit, layout
