#!/usr/bin/env python3
"""Isolated temporary-repository fixture tests for repository completeness verification."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from verify_repo_completeness import get_required_inventory

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts/verify_repo_completeness.py"


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )


def _run_cli(repo: Path, mode: str, ref: str = "HEAD") -> subprocess.CompletedProcess[str]:
    cmd = [sys.executable, str(SCRIPT), "--root", str(repo), "--mode", mode]
    if mode == "committed":
        cmd.extend(["--ref", ref])
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", check=False)


def _init_complete_fixture_repo(repo: Path) -> None:
    """Create a disposable Git repo containing all required inventory documents."""
    shutil.copy2(ROOT / ".gitignore", repo / ".gitignore")
    for rel in get_required_inventory():
        src = ROOT / rel
        dst = repo / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    _git(repo, "init")
    _git(repo, "config", "user.name", "ShipProof Test")
    _git(repo, "config", "user.email", "test@shipproof.local")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "chore: initial complete fixture")


def test_01_ignored_required_data_doc() -> None:
    """1. Required Markdown document ignored by a broad data/ rule is detected."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        # Re-introduce the broad unanchored data/ rule and remove data/ from index
        gi = repo / ".gitignore"
        gi.write_text(gi.read_text(encoding="utf-8").replace("/data/", "data/"), encoding="utf-8")
        _git(repo, "rm", "-r", "--cached", "specs/002-system-architecture/data")
        _git(repo, "commit", "-am", "test: broad data/ ignore")

        res = _run_cli(repo, "working")
        assert res.returncode == 1, res.stdout
        assert "Ignored specification/documentation file: specs/002-system-architecture/data/data-dictionary.md" in res.stdout
        assert "Required document matched by .gitignore: specs/002-system-architecture/data/data-dictionary.md" in res.stdout


def test_02_local_doc_missing_from_committed_tree() -> None:
    """2. Required document present locally but missing from committed tree fails committed mode."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        _git(repo, "rm", "--cached", "specs/002-system-architecture/data/entity-inventory.md")
        _git(repo, "commit", "-m", "test: drop entity-inventory from tree")

        # Working mode passes (not ignored, present on disk), committed mode fails
        res_work = _run_cli(repo, "working")
        assert res_work.returncode == 0, res_work.stdout
        res_comm = _run_cli(repo, "committed", "HEAD")
        assert res_comm.returncode == 1, res_comm.stdout
        assert "Required document missing from committed tree 'HEAD': specs/002-system-architecture/data/entity-inventory.md" in res_comm.stdout


def test_03_staged_new_specification_doc() -> None:
    """3. Legitimately staged new specification document passes staged mode."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        new_spec = repo / "specs/003-monorepo-scaffold/spec.md"
        new_spec.parent.mkdir(parents=True, exist_ok=True)
        new_spec.write_text("# SPEC-003 Draft\n", encoding="utf-8")

        # Before staging: working passes (drafting allowed), staged fails
        assert _run_cli(repo, "working").returncode == 0
        res_unstaged = _run_cli(repo, "staged")
        assert res_unstaged.returncode == 1, res_unstaged.stdout
        assert "Local document absent from Git index" in res_unstaged.stdout

        # After staging: staged passes
        _git(repo, "add", "specs/003-monorepo-scaffold/spec.md")
        res_staged = _run_cli(repo, "staged")
        assert res_staged.returncode == 0, res_staged.stdout


def test_04_complete_committed_tree() -> None:
    """4. Complete committed specification tree passes all three modes."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        for mode in ("working", "staged", "committed"):
            res = _run_cli(repo, mode)
            assert res.returncode == 0, f"Mode {mode} failed: {res.stdout}\n{res.stderr}"


def test_05_runtime_data_exclusion_preserved() -> None:
    """5. Legitimate runtime-data directories (/data/, pgdata/, seaweedfs-data/) remain ignored."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        for runtime_rel in ("data/pg/base.dat", "pgdata/PG_VERSION", "seaweedfs-data/volume.dat"):
            p = repo / runtime_rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("runtime", encoding="utf-8")
            chk = subprocess.run(
                ["git", "-C", str(repo), "check-ignore", "-q", runtime_rel],
                check=False,
            )
            assert chk.returncode == 0, f"Runtime path should be ignored: {runtime_rel}"
        assert _run_cli(repo, "committed").returncode == 0


def test_06_missing_mandatory_data_doc() -> None:
    """6. Missing mandatory data architecture document is detected in working and committed modes."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        (repo / "specs/002-system-architecture/data/data-lifecycle.md").unlink()
        _git(repo, "add", "-u")
        _git(repo, "commit", "-m", "test: remove data-lifecycle.md")

        for mode in ("working", "staged", "committed"):
            res = _run_cli(repo, mode)
            assert res.returncode == 1, f"Mode {mode} should fail when data-lifecycle.md is missing"
            assert "data-lifecycle.md" in res.stdout


def test_07_uncommitted_future_drafts_allowed_in_committed_mode() -> None:
    """7. Legitimate uncommitted drafts absent from HEAD do not fail committed mode."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        draft = repo / "specs/003-monorepo-foundation/spec.md"
        draft.parent.mkdir(parents=True, exist_ok=True)
        draft.write_text("# SPEC-003 Draft\n", encoding="utf-8")

        assert _run_cli(repo, "working").returncode == 0
        res_comm = _run_cli(repo, "committed", "HEAD")
        assert res_comm.returncode == 0, res_comm.stdout


def test_08_required_doc_missing_from_committed_ref() -> None:
    """8. A required document genuinely missing from the selected Git ref fails committed mode."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        _git(repo, "rm", "specs/002-system-architecture/spec.md")
        _git(repo, "commit", "-m", "test: remove spec.md")

        res_comm = _run_cli(repo, "committed", "HEAD")
        assert res_comm.returncode == 1, res_comm.stdout
        assert "Required document missing from committed tree 'HEAD': specs/002-system-architecture/spec.md" in res_comm.stdout


def test_09_staged_spec_doc_missing_from_index() -> None:
    """9. A new local specification document not yet staged fails staged mode."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        draft = repo / "specs/004-local-infrastructure/spec.md"
        draft.parent.mkdir(parents=True, exist_ok=True)
        draft.write_text("# SPEC-004 Draft\n", encoding="utf-8")

        res_staged = _run_cli(repo, "staged")
        assert res_staged.returncode == 1, res_staged.stdout
        assert "Local document absent from Git index" in res_staged.stdout


def test_10_older_ref_valid_with_newer_local_spec() -> None:
    """10. Validating an older Git ref passes even when a newer specification is committed locally."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        newer = repo / "specs/003-monorepo-foundation/spec.md"
        newer.parent.mkdir(parents=True, exist_ok=True)
        newer.write_text("# SPEC-003 Committed\n", encoding="utf-8")
        _git(repo, "add", ".")
        _git(repo, "commit", "-m", "docs: add SPEC-003")

        res_old = _run_cli(repo, "committed", "HEAD~1")
        assert res_old.returncode == 0, res_old.stdout


def test_11_spec003_required_doc_deleted() -> None:
    """11. Required SPEC-003 document deleted is detected in working and committed modes."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        (repo / "specs/003-monorepo-foundation/contracts/health-api.md").unlink()
        _git(repo, "add", "-u")
        _git(repo, "commit", "-m", "test: remove spec003 health-api.md")
        for mode in ("working", "staged", "committed"):
            res = _run_cli(repo, mode)
            assert res.returncode == 1, f"{mode} should fail: {res.stdout}"
            assert "contracts/health-api.md" in res.stdout


def test_12_spec003_required_doc_ignored() -> None:
    """12. Required SPEC-003 document ignored by Git is detected."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        gi = repo / ".gitignore"
        gi.write_text(gi.read_text(encoding="utf-8") + "\ncontracts/\n", encoding="utf-8")
        _git(repo, "rm", "-r", "--cached", "specs/003-monorepo-foundation/contracts")
        _git(repo, "commit", "-am", "test: ignore contracts")
        res = _run_cli(repo, "working")
        assert res.returncode == 1, res.stdout
        assert "Required document matched by .gitignore: specs/003-monorepo-foundation/contracts/health-api.md" in res.stdout


def test_13_spec003_doc_absent_from_staged_index() -> None:
    """13. Required SPEC-003 document present on disk but missing from staged index fails staged mode."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        _git(repo, "rm", "--cached", "specs/003-monorepo-foundation/plan.md")
        res = _run_cli(repo, "staged")
        assert res.returncode == 1, res.stdout
        assert "Required document missing from Git staging index: specs/003-monorepo-foundation/plan.md" in res.stdout


def test_14_historical_ref_without_spec003_passes() -> None:
    """14. Historical ref without SPEC-003 committed passes committed mode even when SPEC-003 exists locally."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        _git(repo, "rm", "-r", "specs/003-monorepo-foundation")
        _git(repo, "commit", "-m", "test: pre-spec003 baseline")
        # Recreate SPEC-003 locally (uncommitted)
        for rel in get_required_inventory():
            if rel.startswith("specs/003-monorepo-foundation/"):
                dst = repo / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / rel, dst)
        res = _run_cli(repo, "committed", "HEAD")
        assert res.returncode == 0, res.stdout


def test_15_committed_inventory_missing_doc() -> None:
    """15. Committed SPEC-003 tree missing a mandatory SPEC-003 document fails committed mode."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        _git(repo, "rm", "specs/003-monorepo-foundation/audit/phase-c-audit-report.md")
        _git(repo, "commit", "-m", "test: drop phase-c-audit-report")
        res = _run_cli(repo, "committed", "HEAD")
        assert res.returncode == 1, res.stdout
        assert "Required document missing from committed tree 'HEAD': specs/003-monorepo-foundation/audit/phase-c-audit-report.md" in res.stdout


def test_16_unauthorized_doc_removal_detected_in_working() -> None:
    """16. Removing a mandatory document from disk without inventory amendment is detected."""
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        (repo / "specs/003-monorepo-foundation/audit/finding-register.md").unlink()
        res = _run_cli(repo, "working")
        assert res.returncode == 1, res.stdout
        assert "Missing required document on disk: specs/003-monorepo-foundation/audit/finding-register.md" in res.stdout


def test_17_simultaneous_file_and_inventory_removal_caught() -> None:
    """17. Removing a required SPEC-003 document from both disk and local inventory check still fails SPEC-003 validator."""
    from verify_spec_003 import validate_spec_003

    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _init_complete_fixture_repo(repo)
        # Copy remaining repo dirs needed by validate_spec_003
        for item in ("docs", "specs", "scripts", ".specify", ".agents", ".kilo", ".github"):
            shutil.copytree(ROOT / item, repo / item, dirs_exist_ok=True)
        for f in ROOT.iterdir():
            if f.is_file() and not (repo / f.name).exists():
                shutil.copy2(f, repo / f.name)
        (repo / "specs/003-monorepo-foundation/audit/phase-d-ratification-report.md").unlink()
        errs, _ = validate_spec_003(repo)
        assert any("Missing SPEC-003 deliverable: audit/phase-d-ratification-report.md" in e for e in errs), errs


def main() -> int:
    tests = [
        test_01_ignored_required_data_doc,
        test_02_local_doc_missing_from_committed_tree,
        test_03_staged_new_specification_doc,
        test_04_complete_committed_tree,
        test_05_runtime_data_exclusion_preserved,
        test_06_missing_mandatory_data_doc,
        test_07_uncommitted_future_drafts_allowed_in_committed_mode,
        test_08_required_doc_missing_from_committed_ref,
        test_09_staged_spec_doc_missing_from_index,
        test_10_older_ref_valid_with_newer_local_spec,
        test_11_spec003_required_doc_deleted,
        test_12_spec003_required_doc_ignored,
        test_13_spec003_doc_absent_from_staged_index,
        test_14_historical_ref_without_spec003_passes,
        test_15_committed_inventory_missing_doc,
        test_16_unauthorized_doc_removal_detected_in_working,
        test_17_simultaneous_file_and_inventory_removal_caught,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}")
    print(f"All {len(tests)} repository completeness fixture tests passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
