from __future__ import annotations

import shutil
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
    "aios-governance",
    "aios-audit",
    "aios-convergence",
    "aios-handoff",
    "aios-remediation",
)


def init_aios(root: Path | str | None = None, templates_root: Path | None = None) -> Tuple[list[str], list[str]]:
    """Initialize minimal .aios structure and the portable skill bundle in a repository.

    Returns a tuple (created, skipped) listing created and skipped paths.
    """
    repo = Path(root or Path.cwd()).resolve()
    templates = Path(templates_root) if templates_root else repo.parent / "templates"
    created: list[str] = []
    skipped: list[str] = []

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
        if src.exists():
            shutil.copyfile(src, dest)
        else:
            dest.write_text(f"# {name}\n\n", encoding="utf-8")
        created.append(str(dest.relative_to(repo)))

    for fname in ("vision.md", "architecture.md"):
        _create_from_template(fname)

    repo_truth = aios / "repo_truth.md"
    if repo_truth.exists():
        skipped.append(str(repo_truth.relative_to(repo)))
    else:
        snapshot = observe_repository(repo)
        tpl = templates / "repo_truth.md"
        if tpl.exists():
            content = tpl.read_text(encoding="utf-8")
        else:
            content = "# Repository Truth\n\n"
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
        skill_dir = skills_root / skill_name
        skill_file = skill_dir / "SKILL.md"
        if skill_file.exists():
            skipped.append(str(skill_file.relative_to(repo)))
            continue
        skill_dir.mkdir(parents=True, exist_ok=True)
        default_skill = (
            "---\n"
            f"name: {skill_name}\n"
            f"description: AIOS workflow capability for {skill_name}. Use when this capability is required for the current objective.\n"
            "---\n\n"
            f"# {skill_name}\n\n"
            "This skill is part of the portable MY-WORKFLOW capability bundle.\n"
        )
        skill_file.write_text(default_skill, encoding="utf-8")
        created.append(str(skill_file.relative_to(repo)))

    return created, skipped
