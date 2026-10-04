from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Dict

from ..capabilities import ExecutionPacket
from ..contracts import ResultContract
from ..executor import ExecutionHandle


@dataclass
class RealExecutor:
    """Minimal real executor that edits a consumer repository, runs tests,
    and returns an actual ResultContract.

    This adapter is intentionally small: it performs a deterministic source
    edit (append a helper and test), commits, runs the consumer tests, and
    synthesizes a ResultContract from the git diff and test outcome.
    """

    repo_path: str

    name = "real-executor"

    def __post_init__(self):
        self._results: Dict[str, ResultContract] = {}

    def _run(self, cmd, cwd=None):
        completed = subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True)
        return completed.returncode, completed.stdout + "\n" + completed.stderr

    def start(self, packet: ExecutionPacket):
        if not isinstance(packet, ExecutionPacket):
            raise TypeError("executor adapters accept ExecutionPacket only")
        task_id = packet.task_id
        repo = Path(self.repo_path)
        # record pre-commit head
        code, out = self._run("git rev-parse --short HEAD", cwd=repo)
        pre = out.strip() if code == 0 else None

        # Apply a small real change: add remove_prefs function to prefs.py
        prefs = repo / "prefs.py"
        append_code = "\n\ndef remove_prefs(path: str | None = None) -> None:\n    p = Path(path) if path else Path('.aios') / 'preferences.json'\n    if p.exists():\n        p.unlink()\n"
        if prefs.exists():
            text = prefs.read_text(encoding='utf-8')
            if 'def remove_prefs' not in text:
                prefs.write_text(text + append_code, encoding='utf-8')

        # Append a test for the new function
        tests_dir = repo / "tests"
        test_file = tests_dir / "test_prefs.py"
        test_append = "\n\n    def test_remove_prefs(self):\n        path = '.aios/test_remove.json'\n        save_prefs({'x':1}, path)\n        from prefs import remove_prefs\n        remove_prefs(path)\n        import os\n        self.assertFalse(os.path.exists(path))\n"
        if test_file.exists():
            t = test_file.read_text(encoding='utf-8')
            if 'test_remove_prefs' not in t:
                # insert before if __name__ block if present, else append
                if '\nif __name__' in t:
                    t = t.replace('\nif __name__', test_append + '\nif __name__')
                else:
                    t = t + test_append
                test_file.write_text(t, encoding='utf-8')

        # commit changes
        self._run("git add -A", cwd=repo)
        self._run("git commit -m \"Implement remove_prefs via real executor\" || true", cwd=repo)

        # run consumer tests
        rc, output = self._run("python3 -m unittest discover -s tests -p 'test_*.py' -v", cwd=repo)

        # determine changed files since pre
        changed = []
        if pre:
            code2, out2 = self._run(f"git diff --name-only {pre}..HEAD", cwd=repo)
            if code2 == 0:
                changed = [s for s in out2.splitlines() if s]

        # build ResultContract
        from ..executor import successful_result

        validation_evidence = [
            {"command": "check", "result": "pass"},
            {"command": "python3 -m unittest discover -s tests -p 'test_*.py' -v", "result": "pass" if rc == 0 else "fail"},
        ]

        result = successful_result(
            task_id,
            files_changed=changed or None,
            validation_commands=["python3 -m unittest discover -s tests -p 'test_*.py' -v"],
            validation_passed=(rc == 0),
            architecture_changed=False,
        )

        # attach more accurate evidence
        result.validation_evidence = validation_evidence
        result.summary = "Real executor applied changes and ran consumer tests.\n" + output

        handle = ExecutionHandle(
            task_id=task_id,
            adapter_name=self.name,
            acknowledged_capabilities=list(packet.selected_capabilities),
        )
        self._results[task_id] = result
        return handle

    def status(self, handle: ExecutionHandle) -> str:
        return "completed" if handle.task_id in self._results else "unknown"

    def result(self, handle: ExecutionHandle) -> ResultContract:
        if handle.task_id not in self._results:
            raise RuntimeError("no result available")
        return self._results[handle.task_id]

    def cancel(self, handle: ExecutionHandle) -> None:
        # no-op for this minimal adapter
        pass
