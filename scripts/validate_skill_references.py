from __future__ import annotations

import re
import sys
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
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LOWER_DESIGN_RE = re.compile(r"(?<![A-Za-z0-9_-])(?:\./)?(?:design\.md|Design\.md)(?![A-Za-z0-9_-])")
PERSONAL_STYLE_RE = re.compile(r"OUTPUT-STYLE|plain words, no dashes|Write everything this skill produces")


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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
    # `.aios/` paths are consumer-project routes, never framework-source files.
    # The framework checkout intentionally does not materialize that directory.
    if reference.startswith(".aios/"):
        return False
    if "0001-x" in reference or reference.endswith("AGENTS.md"):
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


def validate_frontmatter(skill_root: Path) -> list[str]:
    errors: list[str] = []
    skill_file = skill_root / "SKILL.md"
    if not skill_file.is_file():
        return [f"missing SKILL.md: {rel(skill_root)}"]
    text = skill_file.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return [f"invalid SKILL.md frontmatter: {rel(skill_file)}"]
    end = text.find("\n---\n", 4)
    if end < 0:
        return [f"unterminated SKILL.md frontmatter: {rel(skill_file)}"]
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            errors.append(f"malformed frontmatter in {rel(skill_file)}: {line}")
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"')
    name = fields.get("name", "")
    if not SKILL_NAME_RE.fullmatch(name) or len(name) > 64:
        errors.append(f"invalid skill name in {rel(skill_file)}: {name!r}")
    elif name != skill_root.name:
        errors.append(
            f"skill name must match its directory in {rel(skill_file)}: "
            f"{name!r} != {skill_root.name!r}"
        )
    description = fields.get("description", "")
    if not description:
        errors.append(f"missing skill description: {rel(skill_file)}")
    elif len(description) > 1024:
        errors.append(f"skill description exceeds 1024 characters: {rel(skill_file)}")
    compatibility = fields.get("compatibility", "")
    if len(compatibility) > 500:
        errors.append(f"skill compatibility exceeds 500 characters: {rel(skill_file)}")
    if PERSONAL_STYLE_RE.search(text):
        errors.append(f"personal output-style preference in {rel(skill_file)}")
    for path in skill_root.rglob("*"):
        if path.is_file() and path.name.startswith("."):
            errors.append(f"hidden local resource in skill package: {rel(path)}")
    return errors


def main() -> int:
    errors: list[str] = []

    skill_names: dict[str, Path] = {}
    source_skills = ROOT / "skills"
    for skill_root in sorted(path for path in source_skills.iterdir() if path.is_dir()):
        errors.extend(validate_frontmatter(skill_root))
        skill_file = skill_root / "SKILL.md"
        if skill_file.is_file():
            text = skill_file.read_text(encoding="utf-8")
            match = re.search(r"^name:\s*([^\n]+)$", text, re.MULTILINE)
            name = match.group(1).strip().strip('"') if match else ""
            if name in skill_names:
                errors.append(f"duplicate skill name {name!r}: {rel(skill_file)} and {rel(skill_names[name])}")
            elif name:
                skill_names[name] = skill_file

    for skill, paths in REQUIRED_SKILL_FILES.items():
        skill_root = ROOT / "skills" / skill
        for path in paths:
            if not (skill_root / path).is_file():
                errors.append(f"missing skill support file: skills/{skill}/{path}")

    for template_name in ("vision.md", "architecture.md", "repo_truth.md"):
        source_template = ROOT / "templates" / template_name
        if not source_template.is_file():
            errors.append(f"missing template: templates/{template_name}")

    for file_path in markdown_files():
        text = file_path.read_text(encoding="utf-8")
        for match in LOWER_DESIGN_RE.finditer(text):
            errors.append(f"{rel(file_path)} uses noncanonical project design contract: {match.group(0)}")

        references = [match.group(1).strip() for match in REFERENCE_RE.finditer(text)]
        references.extend(match.group(1).strip() for match in LINK_RE.finditer(text))
        for reference in references:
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

        if file_path.is_relative_to(ROOT / "skills") and re.search(r"(?:^|[\s(])/(?:Users|home|workspace)/", text):
            errors.append(f"portable skill contains an absolute machine path: {rel(file_path)}")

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
