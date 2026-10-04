from __future__ import annotations

import shutil
from importlib import resources
from pathlib import Path
from typing import Tuple

from .context import sync_orchestra_context
from .repo import observe_repository


def _bundle_skill_root() -> Path:
    """Return canonical source skills from the checkout or installed wheel."""
    source_root = Path(__file__).resolve().parents[1] / "skills"
    if source_root.is_dir():
        return source_root
    return Path(resources.files("aios_control").joinpath("resources", "skills"))


def installed_skill_root() -> Path:
    """Return canonical wheel/checkout skills used to generate project context."""
    return _bundle_skill_root()


def installed_docs_root() -> Path:
    """Return the installed human-facing ORCHESTRA documentation directory."""
    source_root = Path(__file__).resolve().parents[1]
    if (source_root / "ORCHESTRA-GUIDE.md").is_file():
        return source_root
    return Path(resources.files("aios_control").joinpath("resources", "docs"))


def _bundle_template_root() -> Path:
    """Return the canonical checkout templates or installed package resources."""
    source_root = Path(__file__).resolve().parents[1] / "templates"
    if source_root.is_dir():
        return source_root
    return Path(resources.files("aios_control").joinpath("resources", "templates"))


def init_aios(root: Path | str | None = None, templates_root: Path | None = None) -> Tuple[list[str], list[str]]:
    """Initialize project truth and generated ORCHESTRA working context.

    Returns a tuple (created, skipped) listing created and skipped paths.
    """
    repo = Path(root or Path.cwd()).resolve()
    created: list[str] = []
    skipped: list[str] = []

    if templates_root:
        templates = Path(templates_root)
    else:
        templates = _bundle_template_root()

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

    context_result = sync_orchestra_context(repo)
    created.extend(
        relative.removeprefix("@root/") if relative.startswith("@root/") else f".orchestra/{relative}"
        for relative in context_result.created
    )
    created.extend(
        relative.removeprefix("@root/") if relative.startswith("@root/") else f".orchestra/{relative}"
        for relative in context_result.updated
    )
    skipped.extend(
        "conflict: " + (
            relative.removeprefix("@root/")
            if relative.startswith("@root/")
            else f".orchestra/{relative}"
        )
        for relative in context_result.conflicts
    )
    if context_result.entrypoint_issue:
        skipped.append(
            "Executor discovery not established: "
            + context_result.entrypoint_issue
            + "\nRequired action: make project-root AGENTS.md a regular writable file and add or repair this section:\n"
            + (context_result.entrypoint_action or "")
        )
    return created, skipped
