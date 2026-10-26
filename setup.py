from pathlib import Path
import shutil

from setuptools import setup
from setuptools.command.build_py import build_py


def _copytree_without_cache(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(
        src,
        dst,
        dirs_exist_ok=True,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo"),
    )


def _remove_cache_artifacts(root: Path) -> None:
    """Keep generated distributions free of local interpreter artifacts."""
    for cache in sorted(root.rglob("__pycache__"), reverse=True):
        if cache.is_dir():
            shutil.rmtree(cache)
    for suffix in ("*.pyc", "*.pyo"):
        for artifact in root.rglob(suffix):
            if artifact.is_file():
                artifact.unlink()


class build_py_with_bundle(build_py):
    """Include the canonical repository resources in the wheel."""

    def run(self):
        super().run()
        package_root = Path(self.build_lib) / "aios_control" / "resources"
        for name in ("skills", "templates"):
            source = Path(__file__).parent / name
            destination = package_root / name
            if not source.is_dir():
                raise FileNotFoundError(f"canonical package source is missing: {source}")
            _copytree_without_cache(source, destination)
        project_context = package_root / "project_context"
        project_context.mkdir(parents=True, exist_ok=True)
        _copytree_without_cache(Path(__file__).parent / "context", project_context)
        _copytree_without_cache(
            Path(__file__).parent / "contracts", package_root / "contracts"
        )
        protocols = project_context / "protocols"
        protocols.mkdir(parents=True, exist_ok=True)
        protocol_sources = {
            "packets.md": Path(__file__).parent / "HANDOFF.md",
            "control-loop.md": Path(__file__).parent / "governance" / "control_loop.md",
            "executor-adapters.md": Path(__file__).parent / "executors" / "adapters.md",
        }
        for name, source in protocol_sources.items():
            if not source.is_file():
                raise FileNotFoundError(f"canonical project protocol is missing: {source}")
            shutil.copyfile(source, protocols / name)
        roles = project_context / "roles"
        roles.mkdir(parents=True, exist_ok=True)
        executor_source = Path(__file__).parent / "EXECUTOR.md"
        if not executor_source.is_file():
            raise FileNotFoundError(f"Executor role guidance is missing: {executor_source}")
        shutil.copyfile(executor_source, roles / "EXECUTOR.md")
        docs_source = Path(__file__).parent
        docs_destination = package_root / "docs"
        docs_destination.mkdir(parents=True, exist_ok=True)
        for name in ("ORCHESTRA-GUIDE.md", "PLANNER.md", "EXECUTOR.md", "HANDOFF.md"):
            source = docs_source / name
            if not source.is_file():
                raise FileNotFoundError(f"framework documentation is missing: {source}")
            shutil.copyfile(source, docs_destination / name)
        bundled_tests = Path(__file__).parent / "aios_control" / "resources" / "tests"
        if not (bundled_tests / "test_proof_smoke.py").is_file():
            raise FileNotFoundError(
                f"required packaged proof tests are missing: {bundled_tests}"
            )
        _copytree_without_cache(bundled_tests, package_root / "tests")
        for name in ("LICENSE.md", "THIRD_PARTY_NOTICES.md"):
            source = Path(__file__).parent / name
            if not source.is_file():
                raise FileNotFoundError(f"distribution notice is missing: {source}")
            shutil.copyfile(source, package_root / name)
        _remove_cache_artifacts(package_root)

setup(
    cmdclass={"build_py": build_py_with_bundle},
    options={"build": {"build_base": ".setuptools-build"}},
)
