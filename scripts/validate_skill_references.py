from __future__ import annotations

import re
import sys
import filecmp
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_SKILL_FILES = {
    "scope": ["SKILL.md", "modes/plan.md", "scope-template.md"],
    "audit": ["SKILL.md", "modes/greenfield.md", "patterns/clean-architecture.md"],
    "architect": ["SKILL.md", "agent-modes/feature.md", "spec-template.md"],
    "develop": ["SKILL.md", "flow/build.md", "ui-guide.md", "ui/implementation.md"],
    "check": ["SKILL.md", "modes/verify.md", "modes/review.md", "review-guide.md"],
    "test": ["SKILL.md", "modes/setup.md", "writing-guide.md"],
    "debug": ["SKILL.md"],
    "document": ["SKILL.md", "templates/pr.md", "templates/changelog.md"],
    "sync": ["SKILL.md"],
    "design": ["SKILL.md", "guides/research.md", "guides/review.md", "templates/design-template.md"],
}

REFERENCE_RE = re.compile(r"`([^`\n]+\.(?:md|yaml|yml|py|sh))`")
LOWER_DESIGN_RE = re.compile(r"(?<![A-Za-z0-9_-])(?:\./)?(?:design\.md|Design\.md)(?![A-Za-z0-9_-])")


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def markdown_files() -> list[Path]:
    roots = [ROOT / "skills", ROOT / "templates", ROOT / "tests", ROOT / "scripts"]
    files = [ROOT / "README.md", ROOT / "AGENTS.md", ROOT / "DESIGN.md"]
    for base in roots:
        if base.exists():
            files.extend(
                path
                for path in base.rglob("*")
                if path.is_file() and path.suffix in {".md", ".py", ".sh"}
            )
    return sorted(set(files))


def is_project_route(reference: str) -> bool:
    return reference in {"DESIGN.md", "./DESIGN.md"} or reference.endswith("/DESIGN.md")


def should_resolve(reference: str) -> bool:
    if "://" in reference:
        return False
    if reference.startswith("/"):
        return False
    if reference.startswith("<"):
        return False
    if any(marker in reference for marker in ("<", ">", "$", "NNNN", "YYYY", "DATE", "…")):
        return False
    if reference.startswith(("docs/", "src/", "packages/", "app/", "lib/")):
        return False
    if " " in reference:
        return False
    return reference.startswith((
        ".aios/",
        "aios_control/",
        "scripts/",
        "skills/",
        "templates/",
        "tests/",
        "./",
        "../",
        "agent-modes/",
        "agents/",
        "approaches/",
        "flow/",
        "guides/",
        "internal/",
        "modes/",
        "patterns/",
        "ui/",
    ))


def candidates_for(file_path: Path, reference: str) -> list[Path]:
    if reference.startswith((".aios/", "aios_control/", "scripts/", "skills/", "templates/", "tests/")):
        return [(ROOT / reference).resolve()]

    candidates = [(file_path.parent / reference).resolve()]
    try:
        relative = file_path.relative_to(ROOT / "skills")
    except ValueError:
        return candidates

    skill_root = ROOT / "skills" / relative.parts[0]
    candidates.append((skill_root / reference).resolve())
    return candidates


def main() -> int:
    errors: list[str] = []

    for skill, paths in REQUIRED_SKILL_FILES.items():
        skill_root = ROOT / "skills" / skill
        packaged_skill_root = ROOT / "aios_control" / "resources" / "skills" / skill
        for path in paths:
            if not (skill_root / path).is_file():
                errors.append(f"missing skill support file: skills/{skill}/{path}")
            if not (packaged_skill_root / path).is_file():
                errors.append(f"missing packaged skill support file: aios_control/resources/skills/{skill}/{path}")

    source_skills = ROOT / "skills"
    packaged_skills = ROOT / "aios_control" / "resources" / "skills"
    if source_skills.is_dir() and packaged_skills.is_dir():
        comparison = filecmp.dircmp(source_skills, packaged_skills)
        stack = [comparison]
        while stack:
            current = stack.pop()
            for name in current.left_only:
                errors.append(f"packaged skill bundle missing source file: {rel(Path(current.left) / name)}")
            for name in current.right_only:
                errors.append(f"packaged skill bundle has extra file: {rel(Path(current.right) / name)}")
            for name in current.diff_files:
                errors.append(f"packaged skill bundle differs from source: {rel(Path(current.left) / name)}")
            stack.extend(current.subdirs.values())
    else:
        errors.append("missing source or packaged skill bundle")

    for template_name in ("vision.md", "architecture.md", "repo_truth.md"):
        source_template = ROOT / "templates" / template_name
        packaged_template = ROOT / "aios_control" / "resources" / "templates" / template_name
        if not source_template.is_file():
            errors.append(f"missing template: templates/{template_name}")
        if not packaged_template.is_file():
            errors.append(f"missing packaged template: aios_control/resources/templates/{template_name}")
        if source_template.is_file() and packaged_template.is_file():
            if source_template.read_text(encoding="utf-8") != packaged_template.read_text(encoding="utf-8"):
                errors.append(f"packaged template differs from source: templates/{template_name}")

    for file_path in markdown_files():
        text = file_path.read_text(encoding="utf-8")
        for match in LOWER_DESIGN_RE.finditer(text):
            errors.append(f"{rel(file_path)} uses noncanonical project design contract: {match.group(0)}")

        for match in REFERENCE_RE.finditer(text):
            reference = match.group(1).strip()
            if is_project_route(reference):
                continue
            if not should_resolve(reference):
                continue
            candidates = candidates_for(file_path, reference)
            if "*" in reference:
                if not any(list(candidate.parent.glob(candidate.name)) for candidate in candidates):
                    errors.append(f"{rel(file_path)} references missing file: {reference}")
                continue

            inside_root = []
            for candidate in candidates:
                try:
                    candidate.relative_to(ROOT)
                except ValueError:
                    continue
                inside_root.append(candidate)
            if inside_root and not any(candidate.exists() for candidate in inside_root):
                errors.append(f"{rel(file_path)} references missing file: {reference}")

    develop_ui = ROOT / "skills" / "develop" / "ui-guide.md"
    design_skill = ROOT / "skills" / "design" / "SKILL.md"
    for file_path in (develop_ui, design_skill):
        text = file_path.read_text(encoding="utf-8")
        if "DESIGN.md" not in text:
            errors.append(f"{rel(file_path)} is missing the DESIGN.md route")
        if "project root" not in text and "project root/context" not in text:
            errors.append(f"{rel(file_path)} does not resolve DESIGN.md from the consuming project")

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
