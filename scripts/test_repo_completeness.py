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


def main() -> int:
    tests = [
        test_01_ignored_required_data_doc,
        test_02_local_doc_missing_from_committed_tree,
        test_03_staged_new_specification_doc,
        test_04_complete_committed_tree,
        test_05_runtime_data_exclusion_preserved,
        test_06_missing_mandatory_data_doc,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}")
    print(f"All {len(tests)} repository completeness fixture tests passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
