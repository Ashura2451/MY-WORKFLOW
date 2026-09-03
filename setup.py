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


setup(cmdclass={"build_py": build_py_with_bundle})