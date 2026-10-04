"""Materialize and safely synchronize the generated project ORCHESTRA context."""

from __future__ import annotations

import hashlib
import json
import os
import stat
import tempfile
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from importlib import metadata, resources
from pathlib import Path, PurePosixPath
from typing import Mapping

from .capabilities import CANONICAL_CAPABILITIES

CONTEXT_SCHEMA_VERSION = 1
MANIFEST_NAME = "manifest.json"
MANIFEST_FORMAT = "orchestra-project-context"
ROOT_ENTRYPOINT = "@root/AGENTS.md"
ROOT_ENTRYPOINT_SOURCE = "root-entrypoint.md"
ROOT_BEGIN = b"<!-- ORCHESTRA:BEGIN -->"
ROOT_END = b"<!-- ORCHESTRA:END -->"


@dataclass
class ContextSyncResult:
    status: str
    source_revision: str
    orchestra_version: str
    created: list[str] = field(default_factory=list)
    updated: list[str] = field(default_factory=list)
    removed: list[str] = field(default_factory=list)
    conflicts: list[str] = field(default_factory=list)
    entrypoint_issue: str | None = None
    entrypoint_action: str | None = None

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def _installed_resource_root():
    source_root = Path(__file__).resolve().parents[1]
    if (source_root / "skills").is_dir() and (source_root / "templates").is_dir():
        return None
    return resources.files("aios_control").joinpath("resources")


def _join(root, *parts: str):
    path = root
    for part in parts:
        path = path.joinpath(part)
    return path


def _walk_files(root, prefix: str = "") -> dict[str, bytes]:
    collected: dict[str, bytes] = {}
    for child in sorted(root.iterdir(), key=lambda item: item.name):
        relative = f"{prefix}/{child.name}" if prefix else child.name
        if child.is_dir():
            collected.update(_walk_files(child, relative))
        elif child.is_file():
            collected[relative] = child.read_bytes()
    return collected


def _root_entrypoint_block(content: bytes) -> bytes:
    return ROOT_BEGIN + b"\n" + content.strip(b"\r\n") + b"\n" + ROOT_END


def _merge_root_entrypoint(
    existing: bytes,
    block: bytes,
    prior_hash: str | None,
    previous_source_hash: str | None,
) -> tuple[bytes | None, str | None]:
    begin_count = existing.count(ROOT_BEGIN)
    end_count = existing.count(ROOT_END)
    actual_hash = _sha256(existing)

    if begin_count == 0 and end_count == 0:
        if prior_hash is not None:
            if prior_hash == previous_source_hash == actual_hash:
                return block + b"\n", None
            return None, "the previously managed ORCHESTRA marker section is missing"
        separator = b""
        if existing:
            separator = b"" if existing.endswith(b"\n\n") else b"\n" if existing.endswith(b"\n") else b"\n\n"
        return existing + separator + block + b"\n", None

    if begin_count != 1 or end_count != 1:
        return None, "AGENTS.md has malformed ORCHESTRA markers; exactly one BEGIN and END marker is required"

    begin = existing.find(ROOT_BEGIN)
    end = existing.find(ROOT_END)
    begin_after = begin + len(ROOT_BEGIN)
    end_after = end + len(ROOT_END)
    if (
        begin >= end
        or (begin > 0 and existing[begin - 1 : begin] != b"\n")
        or existing[begin_after : begin_after + 1] not in {b"\n", b"\r"}
        or (end > 0 and existing[end - 1 : end] != b"\n")
        or (end_after < len(existing) and existing[end_after : end_after + 1] not in {b"\n", b"\r"})
    ):
        return None, "AGENTS.md has malformed ORCHESTRA markers; markers must be standalone lines in BEGIN/END order"

    return existing[:begin] + block + existing[end_after:], None


def _read_source_files() -> dict[str, bytes]:
    root = _installed_resource_root()
    if root is None:
        checkout = Path(__file__).resolve().parents[1]
        resources_root = checkout
        context_root = checkout / "context"
        contract_root = checkout / ".aios" / "contracts"
        protocol_sources = {
            "protocols/packets.md": checkout / "HANDOFF.md",
            "protocols/control-loop.md": checkout / ".aios" / "governance" / "control_loop.md",
            "protocols/executor-adapters.md": checkout / ".aios" / "executors" / "adapters.md",
        }
        executor_role = checkout / "EXECUTOR.md"
    else:
        resources_root = root
        context_root = _join(root, "project_context")
        contract_root = _join(root, "contracts")
        protocol_root = _join(root, "project_context", "protocols")
        protocol_sources = {
            f"protocols/{path.name}": path
            for path in protocol_root.iterdir()
            if path.is_file()
        }
        executor_role = _join(root, "project_context", "roles", "EXECUTOR.md")

    generated = {
        f"skills/{path}": content
        for path, content in _walk_files(_join(resources_root, "skills")).items()
    }
    generated.update(
        {
            f"templates/{path}": content
            for path, content in _walk_files(_join(resources_root, "templates")).items()
        }
    )
    generated.update(
        {
            f"contracts/{path}": content
            for path, content in _walk_files(contract_root).items()
        }
    )
    generated.update({key: path.read_bytes() for key, path in protocol_sources.items()})
    generated["roles/EXECUTOR.md"] = executor_role.read_bytes()
    context_files = _walk_files(context_root)
    root_entrypoint = context_files.pop(ROOT_ENTRYPOINT_SOURCE, None)
    if root_entrypoint is None:
        raise FileNotFoundError(f"canonical root Executor entrypoint is missing from {context_root}")
    for path, content in context_files.items():
        generated[path] = content
    generated[ROOT_ENTRYPOINT] = _root_entrypoint_block(root_entrypoint)
    return generated


def canonical_context_files() -> dict[str, bytes]:
    """Return exact canonical bytes used to generate a consumer snapshot."""
    return _read_source_files()


def _capability_registry_digest() -> str:
    registry = {
        name: {
            "title": capability.title,
            "purpose": capability.purpose,
            "actor": capability.actor,
            "when_applicable": capability.when_applicable,
            "inputs": capability.inputs,
            "outputs": capability.outputs,
            "validation": capability.validation,
            "risk": capability.risk,
            "delivery": capability.delivery,
            "context_paths": capability.context_paths,
        }
        for name, capability in sorted(CANONICAL_CAPABILITIES.items())
    }
    encoded = json.dumps(registry, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def _package_version() -> str:
    try:
        return metadata.version("orchestra")
    except metadata.PackageNotFoundError:
        return "development-checkout"


def _source_revision(files: Mapping[str, bytes]) -> str:
    inventory = {name: _sha256(content) for name, content in sorted(files.items())}
    return _inventory_revision(inventory)


def _inventory_revision(inventory: Mapping[str, str]) -> str:
    encoded = json.dumps(inventory, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _destination(project_root: Path, context_root: Path, relative: str) -> Path:
    if relative == ROOT_ENTRYPOINT:
        return project_root / "AGENTS.md"
    path = PurePosixPath(relative)
    if path.is_absolute() or not path.parts or any(part in {"", ".", ".."} for part in path.parts):
        raise ValueError(f"unsafe generated context path: {relative!r}")
    destination = context_root.joinpath(*path.parts)
    destination.resolve().relative_to(context_root.resolve())
    return destination


def _load_manifest(path: Path) -> dict[str, object] | None:
    if not path.exists():
        return None
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read ORCHESTRA context manifest {path}: {exc}") from exc
    if not isinstance(manifest, dict) or manifest.get("format") != MANIFEST_FORMAT:
        raise ValueError(f"unrecognized ORCHESTRA context manifest: {path}")
    files = manifest.get("files")
    source_files = manifest.get("source_files")
    if not isinstance(files, dict) or not all(
        isinstance(name, str) and isinstance(digest, str) for name, digest in files.items()
    ):
        raise ValueError(f"invalid generated file inventory in ORCHESTRA context manifest: {path}")
    if not isinstance(source_files, dict) or not all(
        isinstance(name, str) and isinstance(digest, str) for name, digest in source_files.items()
    ):
        raise ValueError(f"invalid source inventory in ORCHESTRA context manifest: {path}")
    if manifest.get("source_revision") != _inventory_revision(source_files):
        raise ValueError(f"source revision does not match manifest inventory: {path}")
    if manifest.get("manifest_sha256") != _manifest_digest(manifest):
        raise ValueError(f"manifest was locally modified or corrupted: {path}")
    return manifest


def _manifest_digest(manifest: Mapping[str, object]) -> str:
    payload = {key: value for key, value in manifest.items() if key != "manifest_sha256"}
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _atomic_write(destination: Path, content: bytes, mode: int = 0o644) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary_name = tempfile.mkstemp(prefix=".orchestra-", dir=destination.parent)
    try:
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(content)
        os.chmod(temporary_name, mode)
        Path(temporary_name).replace(destination)
    finally:
        Path(temporary_name).unlink(missing_ok=True)


def sync_orchestra_context(
    root: Path | str | None = None,
    *,
    source_files: Mapping[str, bytes] | None = None,
) -> ContextSyncResult:
    """Synchronize generated files without replacing local modifications."""
    project_root = Path(root or Path.cwd()).resolve()
    context_root = project_root / ".orchestra"
    if context_root.exists() and not context_root.is_dir():
        raise ValueError(f"project context path exists but is not a directory: {context_root}")
    context_root.mkdir(parents=True, exist_ok=True)

    desired = dict(source_files) if source_files is not None else _read_source_files()
    if not desired:
        raise ValueError("canonical ORCHESTRA project context is empty")
    for relative, content in desired.items():
        if not isinstance(content, bytes):
            raise TypeError(f"context source content must be bytes: {relative}")
        _destination(project_root, context_root, relative)

    manifest_path = context_root / MANIFEST_NAME
    previous = _load_manifest(manifest_path)
    previous_files = previous.get("files", {}) if previous else {}
    assert isinstance(previous_files, dict)
    expected_hashes = {name: _sha256(content) for name, content in desired.items()}
    revision = _source_revision(desired)
    version = _package_version()
    created: list[str] = []
    updated: list[str] = []
    removed: list[str] = []
    conflicts: list[str] = []
    current_hashes: dict[str, str] = {}
    entrypoint_issue: str | None = None
    previous_sources = previous.get("source_files", {}) if previous else {}
    assert isinstance(previous_sources, dict)

    for relative, content in desired.items():
        destination = _destination(project_root, context_root, relative)
        if relative == ROOT_ENTRYPOINT:
            prior_hash = previous_files.get(relative)
            previous_source_hash = previous_sources.get(relative)
            if destination.is_symlink() or (destination.exists() and not destination.is_file()):
                entrypoint_issue = "project-root AGENTS.md is not a regular file and was not modified"
                conflicts.append(relative)
                continue
            if destination.is_file():
                try:
                    existing = destination.read_bytes()
                except OSError as exc:
                    entrypoint_issue = f"project-root AGENTS.md could not be read safely: {exc}"
                    conflicts.append(relative)
                    continue
                actual_hash = _sha256(existing)
                merged, issue = _merge_root_entrypoint(
                    existing,
                    content,
                    prior_hash if isinstance(prior_hash, str) else None,
                    previous_source_hash if isinstance(previous_source_hash, str) else None,
                )
                if issue:
                    entrypoint_issue = issue
                    conflicts.append(relative)
                    current_hashes[relative] = actual_hash
                    continue
                assert merged is not None
                if merged != existing:
                    mode = stat.S_IMODE(destination.stat().st_mode)
                    if not mode & 0o222:
                        entrypoint_issue = "project-root AGENTS.md is not writable and was not modified"
                        conflicts.append(relative)
                        current_hashes[relative] = actual_hash
                        continue
                    try:
                        _atomic_write(destination, merged, mode)
                    except OSError as exc:
                        entrypoint_issue = f"project-root AGENTS.md could not be updated safely: {exc}"
                        conflicts.append(relative)
                        current_hashes[relative] = actual_hash
                        continue
                    updated.append(relative)
                current_hashes[relative] = _sha256(merged)
            else:
                try:
                    _atomic_write(destination, content)
                except OSError as exc:
                    entrypoint_issue = f"project-root AGENTS.md could not be created safely: {exc}"
                    conflicts.append(relative)
                    continue
                created.append(relative)
                current_hashes[relative] = _sha256(content)
            continue

        destination.parent.mkdir(parents=True, exist_ok=True)
        expected_hash = expected_hashes[relative]
        prior_hash = previous_files.get(relative)
        if destination.is_file():
            actual_hash = _sha256(destination.read_bytes())
            if actual_hash == expected_hash:
                current_hashes[relative] = expected_hash
                continue
            if prior_hash is None:
                conflicts.append(relative)
                continue
            if actual_hash != prior_hash:
                conflicts.append(relative)
                current_hashes[relative] = prior_hash
                continue
            _atomic_write(destination, content)
            updated.append(relative)
            current_hashes[relative] = expected_hash
            continue
        if destination.exists():
            conflicts.append(relative)
            continue
        _atomic_write(destination, content)
        created.append(relative)
        current_hashes[relative] = expected_hash

    if previous:
        for relative, prior_hash in previous_files.items():
            if relative in desired:
                continue
            destination = _destination(project_root, context_root, relative)
            if not destination.exists():
                continue
            if destination.is_file() and _sha256(destination.read_bytes()) == prior_hash:
                destination.unlink()
                removed.append(relative)
            else:
                conflicts.append(relative)
                current_hashes[relative] = prior_hash

    for relative in previous_files:
        _destination(project_root, context_root, relative)

    for directory in sorted(
        (path for path in context_root.rglob("*") if path.is_dir()),
        key=lambda path: len(path.parts),
        reverse=True,
    ):
        if not any(directory.iterdir()) and directory != context_root:
            directory.rmdir()

    stable_manifest = {
        "format": MANIFEST_FORMAT,
        "context_schema_version": CONTEXT_SCHEMA_VERSION,
        "orchestra_version": version,
        "source_revision": revision,
        "capability_registry_sha256": _capability_registry_digest(),
        "source_files": expected_hashes,
        "files": dict(sorted(current_hashes.items())),
    }
    previous_stable = (
        {
            key: value
            for key, value in previous.items()
            if key not in {"generated_at", "manifest_sha256"}
        }
        if previous
        else None
    )
    if previous_stable == stable_manifest:
        manifest = dict(previous)
    else:
        manifest = {
            **stable_manifest,
            "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
        manifest["manifest_sha256"] = _manifest_digest(manifest)
    manifest_bytes = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8")
    if not manifest_path.exists() or manifest_path.read_bytes() != manifest_bytes:
        _atomic_write(manifest_path, manifest_bytes)

    if conflicts:
        status = "conflicts"
    elif previous is None:
        status = "created"
    elif created or updated or removed or previous.get("source_revision") != revision:
        status = "updated"
    else:
        status = "current"

    return ContextSyncResult(
        status=status,
        source_revision=revision,
        orchestra_version=version,
        created=created,
        updated=updated,
        removed=removed,
        conflicts=sorted(set(conflicts)),
        entrypoint_issue=entrypoint_issue,
        entrypoint_action=(desired[ROOT_ENTRYPOINT].decode("utf-8") if entrypoint_issue else None),
    )
