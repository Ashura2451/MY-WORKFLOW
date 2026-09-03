from __future__ import annotations

import shutil
from contextlib import ExitStack
from importlib import resources
from pathlib import Path
from typing import Tuple

from .repo import observe_repository

CORE_SKILLS = (
    "scope",
    "audit",
    "architect",
    "develop",
    "check",
    "test",
    "debug",
    "document",
    "sync",
    "design",
    "aios-governance",
    "aios-audit",
    "aios-convergence",
    "aios-handoff",
    "aios-remediation",
)


def _bundle_skill_root() -> Path:
    """Return the canonical checkout skills or installed package resources."""
    source_root = Path(__file__).resolve().parents[1] / "skills"
    if source_root.is_dir():
        return source_root
    return Path(resources.files("aios_control").joinpath("resources", "skills"))


def _bundle_template_root() -> Path:
    """Return the canonical checkout templates or installed package resources."""
    source_root = Path(__file__).resolve().parents[1] / "templates"
    if source_root.is_dir():
        return source_root
    return Path(resources.files("aios_control").joinpath("resources", "templates"))


def _copy_resource_tree(source: Path, destination: Path) -> None:
    shutil.copytree(source, destination)


def init_aios(root: Path | str | None = None, templates_root: Path | None = None) -> Tuple[list[str], list[str]]:
    """Initialize minimal .aios structure and the real portable skill bundle in a repository.

    Returns a tuple (created, skipped) listing created and skipped paths.
    """
    repo = Path(root or Path.cwd()).resolve()
    created: list[str] = []
    skipped: list[str] = []

    stack = ExitStack()
    try:
        if templates_root:
            templates = Path(templates_root)
        else:
            templates = _bundle_template_root()

        try:
            bundled_skill_root = _bundle_skill_root()
        except FileNotFoundError:
            bundled_skill_root = _bundle_skill_root()

        aios = repo / ".aios"
        aios.mkdir(parents=True, exist_ok=True)

        decisions = aios / "decisions"
        evidence = aios / "evidence"
        for d in (decisions, evidence):
            if not d.exists():
                d.mkdir(parents=True, exist_ok=True)
                created.append(str(d.relative_to(repo)))
            else:
                skipped.append(str(d.relative_to(repo)))

        def _create_from_template(name: str):
            dest = aios / name
            if dest.exists():
                skipped.append(str(dest.relative_to(repo)))
                return
            src = templates / name
            if not src.is_file():
                raise FileNotFoundError(f"bundled canonical template is missing: {src}")
            shutil.copyfile(src, dest)
            created.append(str(dest.relative_to(repo)))

        for fname in ("vision.md", "architecture.md"):
            _create_from_template(fname)

        repo_truth = aios / "repo_truth.md"
        if repo_truth.exists():
            skipped.append(str(repo_truth.relative_to(repo)))
        else:
            snapshot = observe_repository(repo)
            tpl = templates / "repo_truth.md"
            if not tpl.is_file():
                raise FileNotFoundError(f"bundled canonical template is missing: {tpl}")
            content = tpl.read_text(encoding="utf-8")
            commit = snapshot.commit or "unknown"
            layout = snapshot.layout_signature or "unknown"
            content = content.rstrip() + "\n\n- Commit: `" + commit + "`\n- Layout signature: `" + layout + "`\n"
            repo_truth.write_text(content, encoding="utf-8")
            created.append(str(repo_truth.relative_to(repo)))

        skills_root = repo / "skills"
        if not skills_root.exists():
            skills_root.mkdir(parents=True, exist_ok=True)
            created.append("skills")
        else:
            skipped.append("skills")

        for skill_name in CORE_SKILLS:
            source_dir = bundled_skill_root / skill_name
            destination_dir = skills_root / skill_name
            if source_dir.is_dir():
                if destination_dir.exists():
                    skipped.append(str(destination_dir.relative_to(repo)))
                    continue
                _copy_resource_tree(source_dir, destination_dir)
                created.append(str(destination_dir.relative_to(repo)))
                continue

            raise FileNotFoundError(f"bundled workflow skill is missing: {source_dir}")

        return created, skipped
    finally:
        stack.close()
