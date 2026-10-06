"""Observe repository reality for truth establishment.

This module inspects the working tree. It does not own canonical truth.
"""

from __future__ import annotations

import hashlib
import os
import subprocess
from pathlib import Path

from .contracts import TruthSnapshot

IGNORE_DIR_NAMES = {".git", ".history", "__pycache__", ".pytest_cache", ".idea"}
SYNC_ARTIFACT_FILES = {".aios/repo_truth.md", "SYSTEM_CHANGELOG.md"}
SYNC_ARTIFACT_DIRS = (".aios/evidence/", ".aios/state/")


def observe_repository(root: str | Path | None = None) -> TruthSnapshot:
    repo = Path(root or Path.cwd()).resolve()
    commit = _git_commit(repo)
    layout = _layout_signature(repo)
    recorded_commit, recorded_layout = _recorded_truth(repo / ".aios" / "repo_truth.md")
    project_truth_state, truth_artifact_states = _project_truth_state(repo)
    is_pure_sync = False
    if recorded_commit and commit and recorded_commit != commit:
        is_pure_sync = _is_pure_sync(repo, recorded_commit, commit)

    working_tree = _working_tree_status(repo)

    return TruthSnapshot(
        commit=commit,
        layout_signature=layout,
        recorded_commit=recorded_commit,
        recorded_layout_signature=recorded_layout,
        project_truth_state=project_truth_state,
        truth_artifact_states=truth_artifact_states,
        vision_present=(repo / ".aios" / "vision.md").is_file(),
        architecture_present=(repo / ".aios" / "architecture.md").is_file(),
        repo_truth_present=(repo / ".aios" / "repo_truth.md").is_file(),
        is_pure_sync=is_pure_sync,
        has_uncommitted_changes=working_tree.has_changes,
        has_uncommitted_sync_changes=working_tree.has_sync_changes,
        has_uncommitted_reality_changes=working_tree.has_reality_changes,
        has_uncommitted_structural_changes=working_tree.has_structural_changes,
    )


def _project_truth_state(repo: Path) -> tuple[str, dict[str, str]]:
    paths = {
        "vision": repo / ".aios" / "vision.md",
        "architecture": repo / ".aios" / "architecture.md",
        "repo_truth": repo / ".aios" / "repo_truth.md",
    }
    states = {name: _truth_artifact_state(path) for name, path in paths.items()}
    present = [state for state in states.values() if state != "missing"]
    if not present:
        return "Unknown", states
    if "missing" in states.values():
        return "Partial", states
    if "unknown" in states.values():
        if all(state == "unknown" for state in states.values()):
            return "Unknown", states
        return "Partial", states
    if all(state in {"uninitialized", "partial"} for state in states.values()):
        return "Uninitialized", states
    if any(state in {"uninitialized", "partial"} for state in states.values()):
        return "Partial", states
    return "Established", states


def _truth_artifact_state(path: Path) -> str:
    if not path.is_file():
        return "missing"
    lines = path.read_text(encoding="utf-8").splitlines()
    for line in lines:
        normalized = line.strip().lstrip("> ").strip().lower().rstrip(".")
        if not normalized.startswith("initialization status:"):
            continue
        status = normalized.split(":", 1)[1].strip()
        if "uninitialized template" in status:
            return "uninitialized"
        if "partial observation" in status:
            return "partial"
        if status in {"unknown", "not assessed"}:
            return "unknown"
    substantive_lines = [
        line.strip()
        for line in lines
        if line.strip() and not line.lstrip().startswith("#")
    ]
    if not substantive_lines:
        return "unknown"
    return "established"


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
        if not _is_sync_artifact(f):
            return False
    return True


class _WorkingTreeStatus:
    def __init__(self) -> None:
        self.has_changes = False
        self.has_sync_changes = False
        self.has_reality_changes = False
        self.has_structural_changes = False


def _working_tree_status(repo: Path) -> _WorkingTreeStatus:
    status = _WorkingTreeStatus()
    try:
        completed = subprocess.run(
            ["git", "status", "--porcelain=v1", "--untracked-files=all"],
            cwd=repo,
            check=False,
            capture_output=True,
            text=True,
        )
    except OSError:
        return status
    if completed.returncode != 0:
        return status

    for line in completed.stdout.splitlines():
        if not line:
            continue
        code = line[:2]
        path = line[3:]
        if " -> " in path:
            path = path.split(" -> ", 1)[1]
        path = path.replace("\\", "/")
        if _is_ignored_local_path(path):
            continue

        status.has_changes = True
        if code == "??" or "D" in code:
            status.has_structural_changes = True
        elif _is_sync_artifact(path):
            status.has_sync_changes = True
        else:
            status.has_reality_changes = True
    return status


def _is_sync_artifact(path: str) -> bool:
    normalized = path.replace("\\", "/")
    return normalized in SYNC_ARTIFACT_FILES or normalized.startswith(SYNC_ARTIFACT_DIRS)


def _is_ignored_local_path(path: str) -> bool:
    normalized = path.replace("\\", "/")
    return normalized == ".idea" or normalized.startswith(".idea/")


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
