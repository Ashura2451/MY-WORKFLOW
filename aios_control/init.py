from __future__ import annotations

import shutil
from pathlib import Path
from typing import Tuple

from .repo import observe_repository


def init_aios(root: Path | str | None = None, templates_root: Path | None = None) -> Tuple[list[str], list[str]]:
    """Initialize minimal .aios structure in the given repository.

    Returns a tuple (created, skipped) listing created and skipped paths.
    """
    repo = Path(root or Path.cwd()).resolve()
    templates = Path(templates_root) if templates_root else repo.parent / "templates"
    created: list[str] = []
    skipped: list[str] = []

    aios = repo / ".aios"
    aios.mkdir(parents=True, exist_ok=True)

    # Ensure decisions/ and evidence/ directories
    decisions = aios / "decisions"
    evidence = aios / "evidence"
    for d in (decisions, evidence):
        if not d.exists():
            d.mkdir(parents=True, exist_ok=True)
            created.append(str(d.relative_to(repo)))
        else:
            skipped.append(str(d.relative_to(repo)))

    # Helper to copy template if missing
    def _create_from_template(name: str):
        dest = aios / name
        if dest.exists():
            skipped.append(str(dest.relative_to(repo)))
            return
        src = templates / name
        if src.exists():
            shutil.copyfile(src, dest)
        else:
            dest.write_text(f"# {name}\n\n", encoding="utf-8")
        created.append(str(dest.relative_to(repo)))

    for fname in ("vision.md", "architecture.md"):
        _create_from_template(fname)

    # repo_truth.md: seed with observed commit and layout when possible
    repo_truth = aios / "repo_truth.md"
    if repo_truth.exists():
        skipped.append(str(repo_truth.relative_to(repo)))
    else:
        # attempt to observe repository
        snapshot = observe_repository(repo)
        # copy template if present
        tpl = (templates / "repo_truth.md")
        if tpl.exists():
            content = tpl.read_text(encoding="utf-8")
        else:
            content = "# Repository Truth\n\n"
        # append baseline metadata
        commit = snapshot.commit or "unknown"
        layout = snapshot.layout_signature or "unknown"
        content = content.rstrip() + "\n\n- Commit: `" + commit + "`\n- Layout signature: `" + layout + "`\n"
        repo_truth.write_text(content, encoding="utf-8")
        created.append(str(repo_truth.relative_to(repo)))

    return created, skipped
