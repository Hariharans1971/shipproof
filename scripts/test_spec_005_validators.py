#!/usr/bin/env python3
"""Controlled positive and negative fixture tests for SPEC-005 CI & quality gates."""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from verify_ci_gate import evaluate_gate
from verify_governance import check_markdown_files
from verify_release_source import validate_release_source
from verify_repo_completeness import get_required_inventory
from verify_spec_005 import REQUIRED_SPEC_005_DOCS, validate_spec_005

ROOT = Path(__file__).resolve().parent.parent


def _copy_spec005_fixture(dst: Path) -> None:
    src_dir = ROOT / "specs/005-ci-quality-gates"
    dst_dir = dst / "specs/005-ci-quality-gates"
    dst_dir.mkdir(parents=True, exist_ok=True)
    for rel in REQUIRED_SPEC_005_DOCS:
        shutil.copy2(src_dir / rel, dst_dir / rel)
    for rel in (".github/workflows/ci.yml", ".github/dependabot.yml", ".coderabbit.yaml"):
        target = dst / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, target)


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )


def test_01_positive_control() -> None:
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _copy_spec005_fixture(repo)
        assert validate_spec_005(repo) == []


def test_02_missing_doc_and_dup_fr_and_cycle() -> None:
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _copy_spec005_fixture(repo)
        (repo / "specs/005-ci-quality-gates/security-gate-matrix.md").unlink()
        assert any("Missing SPEC-005 deliverable" in e for e in validate_spec_005(repo))

    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _copy_spec005_fixture(repo)
        spec = repo / "specs/005-ci-quality-gates/spec.md"
        spec.write_text(spec.read_text(encoding="utf-8") + "\n| `SPEC-005-FR-001` | Dup | |\n", encoding="utf-8")
        assert any("Duplicate SPEC-005-FR IDs" in e for e in validate_spec_005(repo))

    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _copy_spec005_fixture(repo)
        tasks = repo / "specs/005-ci-quality-gates/tasks.md"
        txt = re.sub(
            r"- \[[ x]\] \*\*SPEC-005-TASK-005\*\*.*",
            "- [ ] **SPEC-005-TASK-005** *(depends on TASK-006)*: cycle test",
            tasks.read_text(encoding="utf-8"),
        )
        tasks.write_text(txt, encoding="utf-8")
        assert any("Task dependency cycle" in e for e in validate_spec_005(repo))


def test_03_invalid_workflow_config_detected() -> None:
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _copy_spec005_fixture(repo)
        wf = repo / ".github/workflows/ci.yml"
        wf.write_text(
            wf.read_text(encoding="utf-8")
            .replace("pull_request:", "pull_request_target:")
            .replace("actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1", "actions/checkout@v4")
            .replace("--head-ref \"$HEAD_REF\"", "--head-ref \"${{ github.head_ref }}\""),
            encoding="utf-8",
        )
        errs = validate_spec_005(repo)
        assert any("pull_request_target" in e for e in errs)
        assert any("not pinned to full 40-char SHA" in e for e in errs)


def test_04_ci_gate_all_8_scenarios() -> None:
    base_ok = {
        "governance": "success",
        "quality-and-tests": "success",
        "contracts-parity": "success",
        "infra-smoke": "success",
        "security": "success",
        "windows-compat": "success",
        "release-source-gate": "skipped",
    }
    assert evaluate_gate(base_ok, "pull_request", "develop") == []

    for bad_state in ("failure", "cancelled", "skipped"):
        bad = dict(base_ok)
        bad["security"] = bad_state
        assert evaluate_gate(bad, "pull_request", "develop"), f"Expected gate failure for {bad_state}"

    missing = dict(base_ok)
    del missing["infra-smoke"]
    assert evaluate_gate(missing, "pull_request", "develop"), "Expected failure on missing job result"

    win_fail = dict(base_ok)
    win_fail["windows-compat"] = "failure"
    assert evaluate_gate(win_fail, "pull_request", "develop"), "Expected failure on windows-compat"

    main_skip = dict(base_ok)
    assert evaluate_gate(main_skip, "pull_request", "main"), "Main PR must require release-source-gate"

    main_fail = dict(base_ok)
    main_fail["release-source-gate"] = "failure"
    assert evaluate_gate(main_fail, "pull_request", "main"), "Main PR must fail on release-source-gate failure"

    main_ok = dict(base_ok)
    main_ok["release-source-gate"] = "success"
    assert evaluate_gate(main_ok, "pull_request", "main") == []


def test_05_release_source_squash_revert_and_hotfix() -> None:
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        shutil.copy2(ROOT / ".gitignore", repo / ".gitignore")
        for rel in get_required_inventory():
            dst = repo / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, dst)
        _git(repo, "init", "-b", "main")
        _git(repo, "config", "user.name", "ShipProof Test")
        _git(repo, "config", "user.email", "test@shipproof.local")
        _git(repo, "add", ".")
        _git(repo, "commit", "-m", "chore: base")
        _git(repo, "branch", "develop")

        # Simulate INC-001 revert history on main
        _git(repo, "checkout", "-b", "feat/accidental")
        (repo / "accidental.txt").write_text("oops\n", encoding="utf-8")
        _git(repo, "add", "accidental.txt")
        _git(repo, "commit", "-m", "feat: accidental")
        _git(repo, "checkout", "main")
        _git(repo, "merge", "--squash", "feat/accidental")
        _git(repo, "commit", "-m", "squash: accidental")
        _git(repo, "revert", "--no-edit", "HEAD")

        # Simulate squash-merge on develop then cut release/0.1.0
        _git(repo, "checkout", "develop")
        _git(repo, "checkout", "-b", "feat/spec-005")
        (repo / "CHANGELOG.md").write_text("# Changelog\n- release prep\n", encoding="utf-8")
        _git(repo, "add", "CHANGELOG.md")
        _git(repo, "commit", "-m", "feat: prep")
        _git(repo, "checkout", "develop")
        _git(repo, "merge", "--squash", "feat/spec-005")
        _git(repo, "commit", "-m", "feat: squash spec-005")
        _git(repo, "checkout", "-b", "release/0.1.0")

        assert validate_release_source(repo, "release/0.1.0", "main", "HEAD", "develop") == []
        bad_branch = validate_release_source(repo, "feat/999-bad", "main", "HEAD", "develop")
        assert any("must originate from release/<semver> or hotfix/*" in e for e in bad_branch)

        # Hotfix from main succeeds
        _git(repo, "checkout", "main")
        _git(repo, "checkout", "-b", "hotfix/0.1.1")
        assert validate_release_source(repo, "hotfix/0.1.1", "main", "HEAD", "develop") == []

        # Orphan branch missing develop/main ancestry fails
        _git(repo, "checkout", "--orphan", "release/orphan")
        _git(repo, "commit", "--allow-empty", "-m", "orphan")
        bad_anc = validate_release_source(repo, "release/0.1.0", "main", "HEAD", "develop")
        assert any("not descended from" in e for e in bad_anc)


def test_06_synthetic_secret_fixture() -> None:
    with tempfile.TemporaryDirectory() as td:
        secret_repo = Path(td) / "secret_repo"
        secret_repo.mkdir()
        (secret_repo / "leak.md").write_text("key=AKIA" + "IOSFODNN7EXAMPLE\n", encoding="utf-8")
        import verify_governance

        orig_root = verify_governance.ROOT
        try:
            verify_governance.ROOT = secret_repo
            _, _, hits, _ = verify_governance.check_markdown_files()
            assert hits == ["leak.md"], f"Expected synthetic secret hit, got {hits}"
        finally:
            verify_governance.ROOT = orig_root


def test_07_runtime_code_format_type_test_contract_fixtures() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        bad_py = tmp / "bad_sample.py"
        bad_py.write_text("import os\nx:int=1\nx='oops'\n", encoding="utf-8")

        ruff_fmt = subprocess.run(["uv", "run", "--locked", "ruff", "format", "--check", str(bad_py)], cwd=str(ROOT), capture_output=True, text=True)
        assert ruff_fmt.returncode != 0, "Expected ruff format failure"

        mypy_res = subprocess.run(["uv", "run", "--locked", "mypy", str(bad_py)], cwd=str(ROOT), capture_output=True, text=True)
        assert mypy_res.returncode != 0, "Expected mypy type failure"

        fail_test = tmp / "test_fail.py"
        fail_test.write_text("def test_fail() -> None:\n    assert 1 == 2\n", encoding="utf-8")
        pytest_res = subprocess.run(["uv", "run", "--locked", "pytest", str(fail_test)], cwd=str(ROOT), capture_output=True, text=True)
        assert pytest_res.returncode != 0, "Expected pytest unit-test failure"

        pnpm_cmd = "pnpm.cmd" if os.name == "nt" else "pnpm"
        mismatch = subprocess.run(
            [
                pnpm_cmd,
                "--filter",
                "@shipproof/contracts",
                "exec",
                "node",
                "--input-type=module",
                "-e",
                "import { HealthResponseSchema } from './src/index.ts'; HealthResponseSchema.parse({ status: 'bad' });",
            ],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        assert mismatch.returncode != 0, "Expected Zod contract mismatch failure"


def test_08_import_boundary_and_lockfile_drift_fixtures() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        pkg = tmp / "dummy_pkg"
        (pkg / "core").mkdir(parents=True)
        (pkg / "domains").mkdir(parents=True)
        (pkg / "__init__.py").write_text("", encoding="utf-8")
        (pkg / "core/__init__.py").write_text("from dummy_pkg import domains\n", encoding="utf-8")
        (pkg / "domains/__init__.py").write_text("", encoding="utf-8")
        cfg = tmp / "importlinter.toml"
        cfg.write_text(
            '[tool.importlinter]\nroot_package = "dummy_pkg"\n'
            '[[tool.importlinter.contracts]]\nname = "no core->domains"\n'
            'type = "forbidden"\nsource_modules = ["dummy_pkg.core"]\nforbidden_modules = ["dummy_pkg.domains"]\n',
            encoding="utf-8",
        )
        env = os.environ.copy()
        env["PYTHONPATH"] = str(tmp)
        il = subprocess.run(
            ["uv", "run", "--locked", "lint-imports", "--config", str(cfg)],
            cwd=str(ROOT),
            env=env,
            capture_output=True,
            text=True,
        )
        assert il.returncode != 0, "Expected import-linter boundary violation failure"

        shutil.copy2(ROOT / "pyproject.toml", tmp / "pyproject.toml")
        shutil.copy2(ROOT / "uv.lock", tmp / "uv.lock")
        pt = tmp / "pyproject.toml"
        pt.write_text(pt.read_text(encoding="utf-8").replace('"ruff>=0.17.6,<0.18"', '"ruff>=99.0.0"'), encoding="utf-8")
        uv_drift = subprocess.run(["uv", "lock", "--check"], cwd=str(tmp), capture_output=True, text=True)
        assert uv_drift.returncode != 0, "Expected uv lock --check drift failure"


def test_09_governance_mode_hermetic_without_pnpm() -> None:
    """Regression: governance mode succeeds even when pnpm is absent from PATH."""
    git_exe = shutil.which("git")
    assert git_exe, "git must be available"
    minimal_path = os.pathsep.join(
        dict.fromkeys([str(Path(sys.executable).parent), str(Path(git_exe).parent)])
    )
    env = os.environ.copy()
    env["PATH"] = minimal_path
    res = subprocess.run(
        [sys.executable, str(ROOT / "scripts/test_spec_005_validators.py"), "--mode", "governance", "--skip-hermetic-self"],
        cwd=str(ROOT),
        env=env,
        capture_output=True,
        text=True,
    )
    assert res.returncode == 0, f"Governance mode failed without pnpm:\n{res.stdout}\n{res.stderr}"


def main() -> int:
    parser = argparse.ArgumentParser(description="SPEC-005 validator and negative fixture tests.")
    parser.add_argument("--mode", choices=("governance", "full"), default="full")
    parser.add_argument("--skip-hermetic-self", action="store_true")
    args = parser.parse_args()

    test_01_positive_control()
    test_02_missing_doc_and_dup_fr_and_cycle()
    test_03_invalid_workflow_config_detected()
    test_04_ci_gate_all_8_scenarios()
    test_05_release_source_squash_revert_and_hotfix()
    test_06_synthetic_secret_fixture()
    if not args.skip_hermetic_self:
        test_09_governance_mode_hermetic_without_pnpm()

    if args.mode == "full":
        test_07_runtime_code_format_type_test_contract_fixtures()
        test_08_import_boundary_and_lockfile_drift_fixtures()
        print("All SPEC-005 validator and negative fixture tests passed (9/9 suites, mode=full).")
    else:
        print("All SPEC-005 governance validator and fixture tests passed (7/7 suites, mode=governance).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
