from __future__ import annotations

import shutil
from dataclasses import dataclass
from importlib import resources
from pathlib import Path
from typing import Tuple

from .context import sync_orchestra_context
from .repo import observe_repository


@dataclass(frozen=True)
class RepositoryTruthSyncResult:
    path: str
    previous_commit: str | None
    observed_commit: str
    previous_layout_signature: str | None
    observed_layout_signature: str
    created: bool


def sync_repository_truth(root: Path | str | None = None) -> RepositoryTruthSyncResult:
    """Refresh only repository metadata that ORCHESTRA can observe directly."""
    repo = Path(root or Path.cwd()).resolve()
    truth_path = repo / ".aios" / "repo_truth.md"
    if (repo / ".aios").is_symlink() or truth_path.is_symlink():
        raise ValueError("refusing to synchronize repository truth through a symlink")

    snapshot = observe_repository(repo)
    if snapshot.commit is None:
        raise ValueError("cannot synchronize repository truth without a readable Git HEAD")

    created = not truth_path.exists()
    if created:
        template = _bundle_template_root() / "repo_truth.md"
        if not template.is_file():
            raise FileNotFoundError(f"bundled canonical template is missing: {template}")
        content = template.read_text(encoding="utf-8")
        marker = "Initialization status: UNINITIALIZED TEMPLATE."
        if content.count(marker) != 1:
            raise ValueError(
                "repository truth template must contain exactly one initialization status marker"
            )
        content = content.replace(
            marker, "Initialization status: PARTIAL OBSERVATION.", 1
        )
        truth_path.parent.mkdir(parents=True, exist_ok=True)
        truth_path.write_text(content, encoding="utf-8")
        snapshot = observe_repository(repo)
        if snapshot.commit is None:
            raise ValueError("cannot synchronize repository truth without a readable Git HEAD")
    else:
        with truth_path.open("r", encoding="utf-8", newline="") as truth_file:
            content = truth_file.read()

    original_content = content
    previous_commit = _truth_metadata_value(content, "Commit")
    previous_layout = _truth_metadata_value(content, "Layout signature")
    content = _set_truth_metadata(content, "Commit", snapshot.commit)
    content = _set_truth_metadata(
        content, "Layout signature", snapshot.layout_signature
    )

    if content != original_content:
        with truth_path.open("w", encoding="utf-8", newline="") as truth_file:
            truth_file.write(content)

    return RepositoryTruthSyncResult(
        path=".aios/repo_truth.md",
        previous_commit=previous_commit,
        observed_commit=snapshot.commit,
        previous_layout_signature=previous_layout,
        observed_layout_signature=snapshot.layout_signature,
        created=created,
    )


def _truth_metadata_value(content: str, label: str) -> str | None:
    prefix = f"- {label}:"
    values = [
        _metadata_value(line, prefix)
        for line in content.splitlines()
        if line.startswith(prefix)
    ]
    if len(values) > 1:
        raise ValueError(f"repository truth contains duplicate {label!r} metadata")
    return values[0] if values else None


def _metadata_value(line: str, prefix: str) -> str:
    return line.partition(":")[2].strip().strip("`")


def _set_truth_metadata(content: str, label: str, value: str) -> str:
    prefix = f"- {label}:"
    lines = content.splitlines(keepends=True)
    matches = [
        index for index, line in enumerate(lines) if line.startswith(prefix)
    ]
    if len(matches) > 1:
        raise ValueError(f"repository truth contains duplicate {label!r} metadata")

    replacement = f"{prefix} `{value}`"
    if matches:
        line = lines[matches[0]]
        ending = "\r\n" if line.endswith("\r\n") else "\n" if line.endswith("\n") else ""
        lines[matches[0]] = replacement + ending
        return "".join(lines)

    headings = [
        index
        for index, line in enumerate(lines)
        if line.rstrip("\r\n") == "## Snapshot Metadata"
    ]
    if len(headings) != 1:
        raise ValueError(
            "repository truth must contain exactly one '## Snapshot Metadata' section "
            "to add missing deterministic metadata"
        )
    heading = lines[headings[0]]
    ending = "\r\n" if "\r\n" in content else "\n"
    if not heading.endswith(("\n", "\r")):
        lines[headings[0]] = heading + ending
    lines.insert(headings[0] + 1, replacement + ending)
    return "".join(lines)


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
    repo_truth_created = False
    if repo_truth.exists():
        skipped.append(str(repo_truth.relative_to(repo)))
    else:
        tpl = templates / "repo_truth.md"
        if not tpl.is_file():
            raise FileNotFoundError(f"bundled canonical template is missing: {tpl}")
        content = tpl.read_text(encoding="utf-8")
        status_marker = "Initialization status: UNINITIALIZED TEMPLATE."
        if content.count(status_marker) != 1:
            raise ValueError(
                "repository truth template must contain exactly one initialization status marker"
            )
        content = content.replace(
            status_marker, "Initialization status: PARTIAL OBSERVATION.", 1
        )
        for marker in (
            "- Commit: `[recorded during initialization]`",
            "- Layout signature: `[recorded during initialization]`",
        ):
            if content.count(marker) != 1:
                raise ValueError(
                    f"repository truth template must contain exactly one {marker!r} marker"
                )
        repo_truth.write_text(content, encoding="utf-8")
        created.append(str(repo_truth.relative_to(repo)))
        repo_truth_created = True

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
    if repo_truth_created:
        snapshot = observe_repository(repo)
        content = repo_truth.read_text(encoding="utf-8")
        expected_markers = (
            "- Commit: `[recorded during initialization]`",
            "- Layout signature: `[recorded during initialization]`",
        )
        replacements = (
            f"- Commit: `{snapshot.commit or 'unknown'}`",
            f"- Layout signature: `{snapshot.layout_signature}`",
        )
        for marker, replacement in zip(expected_markers, replacements):
            if content.count(marker) != 1:
                raise ValueError(
                    f"repository truth template must contain exactly one {marker!r} marker"
                )
            content = content.replace(marker, replacement, 1)
        repo_truth.write_text(content, encoding="utf-8")
    return created, skipped
