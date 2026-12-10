#!/usr/bin/env python3
"""Controlled positive and negative fixture tests for scripts/verify_spec_003.py."""

from __future__ import annotations

import shutil
import sys
import tempfile
from pathlib import Path

from verify_spec_003 import validate_spec_003

ROOT = Path(__file__).resolve().parent.parent


def _copy_repo_to_temp(tmp_root: Path) -> None:
    for item in ("docs", "specs", "scripts", ".specify", ".agents", ".kilo", ".github"):
        src = ROOT / item
        if src.exists():
            shutil.copytree(src, tmp_root / item)
    for f in ROOT.iterdir():
        if f.is_file():
            shutil.copy2(f, tmp_root / f.name)


def test_01_positive_control() -> None:
    errors, counts = validate_spec_003(ROOT)
    assert not errors, f"Positive control failed: {errors}"
    assert counts["frs"] == 14 and counts["nfrs"] == 8 and counts["acs"] == 20


def test_02_detects_missing_deliverable() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        (tmp / "specs/003-monorepo-foundation/contracts/health-api.md").unlink()
        errors, _ = validate_spec_003(tmp)
        assert any("Missing SPEC-003 deliverable: contracts/health-api.md" in e for e in errors), errors


def test_03_detects_duplicate_fr() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        p = tmp / "specs/003-monorepo-foundation/spec.md"
        p.write_text(p.read_text(encoding="utf-8").replace("SPEC-003-FR-002", "SPEC-003-FR-001", 1), encoding="utf-8")
        errors, _ = validate_spec_003(tmp)
        assert any("Duplicate SPEC-003-FR-XXX" in e for e in errors), errors


def test_04_detects_unknown_req_ref() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        p = tmp / "specs/003-monorepo-foundation/tasks.md"
        p.write_text(p.read_text(encoding="utf-8").replace("`SPEC-003-FR-004`", "`SPEC-003-FR-999`", 1), encoding="utf-8")
        errors, _ = validate_spec_003(tmp)
        assert any("references unknown requirement SPEC-003-FR-999" in e for e in errors), errors


def test_05_detects_missing_ac() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        p = tmp / "specs/003-monorepo-foundation/acceptance-criteria.md"
        p.write_text(p.read_text(encoding="utf-8").replace("`SPEC-003-AC-020`", "REMOVED"), encoding="utf-8")
        errors, _ = validate_spec_003(tmp)
        assert any("Expected 20 SPEC-003-AC-XXX" in e for e in errors), errors


def test_06_detects_missing_traceability_row() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        p = tmp / "specs/003-monorepo-foundation/traceability/requirement-task-matrix.md"
        p.write_text(p.read_text(encoding="utf-8").replace("`SPEC-003-FR-014`", "`SPEC-003-FR-999`"), encoding="utf-8")
        errors, _ = validate_spec_003(tmp)
        assert any("Requirement missing from requirement-task-matrix.md: SPEC-003-FR-014" in e for e in errors), errors


def test_07_detects_unknown_task_dep() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        p = tmp / "specs/003-monorepo-foundation/tasks.md"
        p.write_text(p.read_text(encoding="utf-8").replace("**Deps:** `T01.2`", "**Deps:** `T99.9`", 1), encoding="utf-8")
        errors, _ = validate_spec_003(tmp)
        assert any("references unknown dependency T99.9" in e for e in errors), errors


def test_08_detects_self_dependency() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        p = tmp / "specs/003-monorepo-foundation/tasks.md"
        p.write_text(p.read_text(encoding="utf-8").replace("**Deps:** `T01.2`", "**Deps:** `T02.1`", 1), encoding="utf-8")
        errors, _ = validate_spec_003(tmp)
        assert any("Self-dependency detected on task T02.1" in e for e in errors), errors


def test_09_detects_task_cycle() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        p = tmp / "specs/003-monorepo-foundation/tasks.md"
        txt = p.read_text(encoding="utf-8").replace(
            "**Deps:** None | **Parallel:** Yes (with `T01.2`)",
            "**Deps:** `T01.2` | **Parallel:** No",
            1,
        ).replace(
            "**Deps:** None | **Parallel:** Yes (with `T01.1`)",
            "**Deps:** `T01.1` | **Parallel:** No",
            1,
        )
        p.write_text(txt, encoding="utf-8")
        errors, _ = validate_spec_003(tmp)
        assert any("Circular task dependency" in e for e in errors), errors


def test_10_detects_missing_operational_prereq() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        p = tmp / "specs/003-monorepo-foundation/tasks.md"
        p.write_text(p.read_text(encoding="utf-8").replace("**Deps:** `T05.2` | **Parallel:** Yes (with `T06.1`, `T06.2`)", "**Deps:** `T04.3` | **Parallel:** Yes (with `T06.1`, `T06.2`)", 1), encoding="utf-8")
        errors, _ = validate_spec_003(tmp)
        assert any("Operational prerequisite missing: T07.1" in e for e in errors), errors


def test_11_detects_missing_downstream_exclusions() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        p = tmp / "specs/003-monorepo-foundation/spec.md"
        p.write_text(p.read_text(encoding="utf-8").replace("Non-Goals & Explicit Downstream Exclusions", "Other Notes"), encoding="utf-8")
        errors, _ = validate_spec_003(tmp)
        assert any("Missing downstream specification exclusions" in e for e in errors), errors


def test_12_detects_missing_human_approval_docket() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        p = tmp / "specs/003-monorepo-foundation/decisions.md"
        p.write_text(p.read_text(encoding="utf-8").replace("`PROP-003-07`", "`PROP-003-99`"), encoding="utf-8")
        errors, _ = validate_spec_003(tmp)
        assert any("Missing decision/open-question ID in decisions.md: PROP-003-07" in e for e in errors), errors


def test_13_detects_premature_checked_task() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        s = tmp / "specs/003-monorepo-foundation/spec.md"
        s.write_text(
            s.read_text(encoding="utf-8").replace(
                "Phase E/F Complete (Pending Manual Browser Check & Phase G Approval)",
                "Phase D Ratified",
            ),
            encoding="utf-8",
        )
        p = tmp / "specs/003-monorepo-foundation/tasks.md"
        p.write_text(p.read_text(encoding="utf-8").replace("- [ ] **T14.1:", "- [x] **T14.1:", 1), encoding="utf-8")
        errors, _ = validate_spec_003(tmp)
        assert any("Prematurely checked implementation tasks" in e for e in errors), errors


def test_14_detects_premature_verification_claim() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        p = tmp / "specs/003-monorepo-foundation/verification.md"
        p.write_text(p.read_text(encoding="utf-8") + "\nRuntime walking skeleton: Passed\n", encoding="utf-8")
        errors, _ = validate_spec_003(tmp)
        assert any("Premature application verification claim" in e for e in errors), errors


def test_15_detects_incorrect_lifecycle_status() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        p = tmp / "specs/003-monorepo-foundation/spec.md"
        p.write_text(
            p.read_text(encoding="utf-8").replace(
                "Phase E/F Complete (Pending Manual Browser Check & Phase G Approval)",
                "Implemented",
            ),
            encoding="utf-8",
        )
        errors, _ = validate_spec_003(tmp)
        assert any("Invalid or premature lifecycle status" in e for e in errors), errors


def test_16_detects_spec002_file_count_drift() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        (tmp / "specs/002-system-architecture/research/open-questions.md").unlink()
        errors, _ = validate_spec_003(tmp)
        assert any("SPEC-002" in e for e in errors), errors


def test_17_reports_accurate_task_counts() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        errors, counts = validate_spec_003(tmp)
        assert not errors, errors
        assert counts["tasks_total"] == 33, counts
        assert counts["tasks_completed"] + counts["tasks_pending"] == counts["tasks_total"], counts
        assert counts["tasks_completed"] == 33, counts
        assert counts["tasks_pending"] == 0, counts


def test_18_detects_changed_pending_task_count() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_repo_to_temp(tmp)
        p = tmp / "specs/003-monorepo-foundation/tasks.md"
        p.write_text(p.read_text(encoding="utf-8").replace("- [x] **T16.1:", "- [ ] **T16.1:", 1), encoding="utf-8")
        errors, counts = validate_spec_003(tmp)
        assert any("Premature SPEC-003 completion status" in e for e in errors), errors
        assert counts["tasks_total"] == 33, counts
        assert counts["tasks_completed"] == 32, counts
        assert counts["tasks_pending"] == 1, counts


def main() -> int:
    tests = [
        test_01_positive_control,
        test_02_detects_missing_deliverable,
        test_03_detects_duplicate_fr,
        test_04_detects_unknown_req_ref,
        test_05_detects_missing_ac,
        test_06_detects_missing_traceability_row,
        test_07_detects_unknown_task_dep,
        test_08_detects_self_dependency,
        test_09_detects_task_cycle,
        test_10_detects_missing_operational_prereq,
        test_11_detects_missing_downstream_exclusions,
        test_12_detects_missing_human_approval_docket,
        test_13_detects_premature_checked_task,
        test_14_detects_premature_verification_claim,
        test_15_detects_incorrect_lifecycle_status,
        test_16_detects_spec002_file_count_drift,
        test_17_reports_accurate_task_counts,
        test_18_detects_changed_pending_task_count,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}")
    print(f"All {len(tests)} SPEC-003 controlled fixture tests passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
