from pathlib import Path
import shutil

from setuptools import setup
from setuptools.command.build_py import build_py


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
            shutil.copytree(source, destination, dirs_exist_ok=True)
        docs_source = Path(__file__).parent
        docs_destination = package_root / "docs"
        docs_destination.mkdir(parents=True, exist_ok=True)
        for name in ("ORCHESTRA-GUIDE.md", "PLANNER.md", "EXECUTOR.md", "HANDOFF.md"):
            source = docs_source / name
            if not source.is_file():
                raise FileNotFoundError(f"framework documentation is missing: {source}")
            shutil.copyfile(source, docs_destination / name)
        for name in ("LICENSE.md", "THIRD_PARTY_NOTICES.md"):
            source = Path(__file__).parent / name
            if not source.is_file():
                raise FileNotFoundError(f"distribution notice is missing: {source}")
            shutil.copyfile(source, package_root / name)


setup(cmdclass={"build_py": build_py_with_bundle})