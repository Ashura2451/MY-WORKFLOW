"""CLI for the ORCHESTRA control plane."""

from __future__ import annotations

import argparse
import json
import sys
import unittest
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from .contracts import Objective
from .executor import ReferenceExecutor, successful_result
from .loop import fresh_truth, run_control_loop
from .policy import assess_risk, assess_truth, classify, select_autonomy, validation_for_risk


def _package_version() -> str:
    try:
        return version("orchestra")
    except PackageNotFoundError:
        return "development checkout"


def _source_proof_test_root() -> Path | None:
    checkout_root = Path(__file__).resolve().parents[1]
    checkout_tests = checkout_root / "tests"
    if (
        (checkout_root / "pyproject.toml").is_file()
        and (checkout_tests / "test_proof_harness.py").is_file()
    ):
        return checkout_tests
    return None


def _installed_smoke_test_root() -> Path:
    if _source_proof_test_root() is not None:
        raise RuntimeError(
            "Installed-package smoke tests must run from a clean installed "
            "distribution outside an ORCHESTRA source checkout"
        )
    bundle_root = Path(__file__).resolve().parent / "resources" / "tests"
    if (bundle_root / "test_proof_smoke.py").is_file():
        return bundle_root
    raise FileNotFoundError(
        "ORCHESTRA installed-package smoke tests are missing from this installation"
    )


def _run_tests(tests_root: Path, scope: str) -> int:
    suite = unittest.defaultTestLoader.discover(str(tests_root), pattern="test_*.py")
    print(f"Verification scope: {scope} ({suite.countTestCases()} tests).")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="ORCHESTRA: the operating system for AI-assisted software engineering")
    parser.add_argument("--version", action="version", version=f"ORCHESTRA {_package_version()}")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("init", help="initialize a project with truth scaffolding and generated .orchestra context")
    sub.add_parser("sync", help="safely refresh generated .orchestra context from this ORCHESTRA installation")
    sub.add_parser("context-revision", help="show the installed generated-context source revision")
    sub.add_parser("skills-path", help="show canonical skill sources used to generate project-local .orchestra/ context")
    sub.add_parser("docs-path", help="show the installed ORCHESTRA guide and role documentation")
    inspect = sub.add_parser("inspect-truth", help="[maintainer] classify a truth snapshot")
    sub.add_parser(
        "sync-repo-truth",
        help="[operator] refresh only observable metadata in .aios/repo_truth.md",
    )
    inspect.add_argument("--commit")
    inspect.add_argument("--recorded-commit")
    inspect.add_argument("--layout")
    inspect.add_argument("--recorded-layout")
    inspect.add_argument("--live", action="store_true", help="observe the current repository")
    inspect.add_argument("--verbose", action="store_true", help="show full snapshot details")
    sub.add_parser(
        "prove",
        help="[maintainer] run the complete deterministic proof suite (source checkout only)",
    )
    sub.add_parser(
        "verify-install",
        help="[operator] run installed-package smoke tests from a clean wheel install only",
    )
    demo = sub.add_parser("demo", help="[maintainer] run a non-production reference control-loop example")
    demo.add_argument("--objective", default="Update a documentation note")
    args = parser.parse_args(argv)

    if args.command == "prove":
        tests_root = _source_proof_test_root()
        if tests_root is None:
            print(
                "The complete deterministic proof suite is available only from "
                "an ORCHESTRA source checkout. Run `orchestra verify-install` "
                "for installed-package smoke tests; these do not prove the full "
                "governance suite.",
                file=sys.stderr,
            )
            return 2
        return _run_tests(
            tests_root, "complete deterministic proof suite from the source checkout"
        )

    if args.command == "verify-install":
        try:
            tests_root = _installed_smoke_test_root()
        except (FileNotFoundError, RuntimeError) as exc:
            print(str(exc), file=sys.stderr)
            return 2
        return _run_tests(
            tests_root,
            "installed-package smoke tests only; not the full deterministic proof suite",
        )

    if args.command == "init":
        from .init import init_aios

        created, skipped = init_aios()
        print("ORCHESTRA initialized.\n")
        if created:
            print("Created:")
            for c in created:
                print("  ", c)
        if skipped:
            print("\nSkipped:")
            for s in skipped:
                print("  ", s)
        print(
            "\nNext:\n"
            "  .aios/ contains project truth; .orchestra/ contains generated ORCHESTRA Executor context.\n"
            "  Init marks truth templates and the metadata-only repository snapshot as uninitialized or partial; establish them before relying on them.\n"
            "  Give the project's .aios/vision.md, .aios/architecture.md, .aios/repo_truth.md, and your objective to your Planner.\n"
            "  If repository facts are missing, carry the Planner's Evidence Request to the Coding Agent and return its EvidencePacket.\n"
            "  Give the Planner's Execution Packet to your Coding Agent, then return its Result Packet to the Planner.\n"
            "  The Executor starts from the project-root AGENTS.md entrypoint and reads only required local skills; refresh with `orchestra sync`.\n"
            "  For UI work, .orchestra/skills/design/ explains the work; the consumer's DESIGN.md defines that product's direction."
        )
        return 1 if any(item.startswith("Executor discovery not established:") for item in skipped) else 0

    if args.command == "sync":
        from .context import sync_orchestra_context

        try:
            result = sync_orchestra_context()
        except (OSError, ValueError) as exc:
            print(f"ORCHESTRA context sync failed: {exc}", file=sys.stderr)
            return 1
        print(f"ORCHESTRA context: {result.status}")
        print(f"Version: {result.orchestra_version}")
        print(f"Source revision: {result.source_revision}")
        if result.entrypoint_issue:
            print(f"Executor discovery not established: {result.entrypoint_issue}", file=sys.stderr)
            print("Required action: add or repair this section in project-root AGENTS.md:", file=sys.stderr)
            print(result.entrypoint_action, file=sys.stderr)
        for label, values in (
            ("Created", result.created),
            ("Updated", result.updated),
            ("Removed", result.removed),
            ("Conflicts", result.conflicts),
        ):
            if values:
                print(f"{label}:")
                for value in values:
                    display = value.removeprefix("@root/") if value.startswith("@root/") else f".orchestra/{value}"
                    print(f"  {display}")
        if result.conflicts:
            print("Local modifications were preserved; resolve conflicts before retrying sync.", file=sys.stderr)
            return 1
        return 0

    if args.command == "context-revision":
        from .context import _source_revision, canonical_context_files

        print(_source_revision(canonical_context_files()))
        return 0

    if args.command == "skills-path":
        from .init import installed_skill_root

        print(installed_skill_root())
        return 0

    if args.command == "docs-path":
        from .init import installed_docs_root

        print(installed_docs_root())
        return 0

    if args.command == "inspect-truth":
        from .contracts import TruthSnapshot
        from .repo import observe_repository

        if args.live:
            snapshot = observe_repository()
        else:
            if not all([args.commit, args.recorded_commit, args.layout, args.recorded_layout]):
                print("inspect-truth requires --live or commit/layout arguments", file=sys.stderr)
                return 2
            snapshot = TruthSnapshot(
                commit=args.commit,
                layout_signature=args.layout,
                recorded_commit=args.recorded_commit,
                recorded_layout_signature=args.recorded_layout,
            )
        status = assess_truth(snapshot)
        if getattr(args, "verbose", False):
            detail = {
                "status": status,
                "observed_commit": snapshot.commit,
                "recorded_commit": snapshot.recorded_commit,
                "observed_layout": snapshot.layout_signature,
                "recorded_layout": snapshot.recorded_layout_signature,
                "project_truth_state": snapshot.project_truth_state,
                "truth_artifact_states": snapshot.truth_artifact_states,
                "vision_present": snapshot.vision_present,
                "architecture_present": snapshot.architecture_present,
                "repo_truth_present": snapshot.repo_truth_present,
                "is_pure_sync": snapshot.is_pure_sync,
                "has_uncommitted_changes": snapshot.has_uncommitted_changes,
                "has_uncommitted_sync_changes": snapshot.has_uncommitted_sync_changes,
                "has_uncommitted_reality_changes": snapshot.has_uncommitted_reality_changes,
                "has_uncommitted_structural_changes": snapshot.has_uncommitted_structural_changes,
            }
            print(json.dumps(detail, indent=2))
        else:
            print(status)
        return 0

    if args.command == "sync-repo-truth":
        from .init import sync_repository_truth
        from .repo import observe_repository

        try:
            result = sync_repository_truth()
            snapshot = observe_repository()
        except (OSError, ValueError) as exc:
            print(f"Repository truth sync failed: {exc}", file=sys.stderr)
            return 1
        print("Operation: REPOSITORY TRUTH SYNC")
        print(f"Target: {result.path}")
        print("Reason: refresh deterministic repository metadata from the live repository.")
        print("Authorization: explicit operator invocation; caller identity is not authenticated.")
        print(f"Evidence: git HEAD `{result.observed_commit}`.")
        print(f"Evidence: observed layout signature `{result.observed_layout_signature}`.")
        if result.created:
            print("Created a partial repository-truth scaffold; project semantics remain unknown.")
        print(
            "Commit: {0} -> {1}".format(
                result.previous_commit or "(missing)", result.observed_commit
            )
        )
        print(
            "Layout signature: {0} -> {1}".format(
                result.previous_layout_signature or "(missing)",
                result.observed_layout_signature,
            )
        )
        print(f"Validation: truth freshness is {assess_truth(snapshot)}.")
        print(f"Truth completeness: {snapshot.project_truth_state}.")
        print("Unchanged: .aios/vision.md and .aios/architecture.md.")
        print(
            "Unknown: project semantics and architecture conformance were not "
            "established by this metadata operation."
        )
        print(
            "If repository evidence conflicts with intended architecture, route "
            "it as ARCHITECTURE DECISION REQUIRED; repository truth sync does "
            "not authorize an architecture change."
        )
        print(
            "For unestablished repository facts, use a bounded Planner Evidence "
            "Request, return the Executor's EvidencePacket, and apply only an "
            "authorized Truth Sync Instruction."
        )
        return 0

    objective = Objective(
        id="demo-1",
        statement=args.objective,
        kind="documentation",
        included_scope=["docs/note.md"],
        functional_acceptance_criteria=["note updated"],
        impact="low",
        blast_radius="isolated",
        uncertainty="low",
        irreversibility="reversible",
        architectural_decision_state="Decided",
    )
    executor = ReferenceExecutor(
        [successful_result("demo-1", ["docs/note.md"], ["scripts/validate_aios_v2.sh"])]
    )
    outcome = run_control_loop(objective, fresh_truth(), executor)
    print(json.dumps(outcome.to_dict(), indent=2))
    print(
        "classification={0} risk={1} autonomy={2} validation={3}".format(
            classify(objective),
            assess_risk(objective),
            select_autonomy(assess_risk(objective), objective),
            ",".join(validation_for_risk(assess_risk(objective))),
        )
    )
    return 0 if outcome.status == "COMPLETE" else 1


if __name__ == "__main__":
    sys.exit(main())
