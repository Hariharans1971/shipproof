#!/usr/bin/env python3
"""Controlled positive-control and 20 negative-fixture tests for SPEC-002 validator."""

from __future__ import annotations

import shutil
import sys
import tempfile
from pathlib import Path

from verify_spec_002 import validate_spec_002

ROOT = Path(__file__).resolve().parent.parent


def _copy_fixture_tree(tmp: Path) -> None:
    shutil.copytree(ROOT / "specs/001-product-specification", tmp / "specs/001-product-specification")
    shutil.copytree(ROOT / "specs/002-system-architecture", tmp / "specs/002-system-architecture")
    shutil.copytree(ROOT / "docs/adr", tmp / "docs/adr")
    (tmp / "docs/releases").mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "docs/releases/SPECIFICATION_REGISTER.md", tmp / "docs/releases/SPECIFICATION_REGISTER.md")
    (tmp / ".specify/memory").mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / ".specify/memory/constitution.md", tmp / ".specify/memory/constitution.md")


def _expect_fail(mutator, expected_substr: str, name: str) -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_fixture_tree(tmp)
        mutator(tmp)
        errs, _ = validate_spec_002(tmp)
        assert errs, f"{name}: expected failure but passed"
        assert any(expected_substr in e for e in errs), f"{name}: expected {expected_substr!r}, got {errs}"


def test_00_positive_control() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_fixture_tree(tmp)
        errs, _ = validate_spec_002(tmp)
        assert not errs, f"Positive control failed unexpectedly: {errs}"


def main() -> int:
    cases = [
        ("01_dup_ar", lambda t: _rep(t, "specs/002-system-architecture/architecture/architecture-requirements.md", "`SPEC-002-AR-002`", "`SPEC-002-AR-001`"), "Duplicate SPEC-002-AR-XXX"),
        ("02_missing_ar", lambda t: _rep(t, "specs/002-system-architecture/architecture/architecture-requirements.md", "| `SPEC-002-AR-025`", "| `REMOVED`"), "Expected >= 25 architecture requirements"),
        ("03_invalid_ac_ref", lambda t: _rep(t, "specs/002-system-architecture/architecture/architecture-requirements.md", "`AC-003`", "`AC-999`"), "unknown SPEC-002-AC-999"),
        ("04_ar_without_ac", lambda t: _rep(t, "specs/002-system-architecture/architecture/architecture-requirements.md", "| `AC-003`, `AC-004` |", "| — |"), "missing acceptance criteria coverage"),
        ("05_missing_fr_mapping", lambda t: _rep(t, "specs/002-system-architecture/traceability/fr-individual-traceability.md", "| `SPEC-001-FR-001`", "| `REMOVED`"), "Missing SPEC-001-FR mappings"),
        ("06_missing_nfr_mapping", lambda t: _rep(t, "specs/002-system-architecture/traceability/requirement-architecture-matrix.md", "`NFR-016`", "`REMOVED`"), "missing SPEC-001-NFR-016"),
        ("07_unknown_fr_ref", lambda t: _rep(t, "specs/002-system-architecture/traceability/fr-individual-traceability.md", "`SPEC-001-FR-122`", "`SPEC-001-FR-999`"), "Unknown SPEC-001-FR IDs"),
        ("08_missing_module", lambda t: _rep(t, "specs/002-system-architecture/traceability/module-architecture-matrix.md", "| `MOD-35`", "| `REMOVED`"), "Missing modules"),
        ("09_dup_module", lambda t: _rep(t, "specs/002-system-architecture/traceability/module-architecture-matrix.md", "| `MOD-34`", "| `MOD-33`"), "Duplicate module mapping"),
        ("10_missing_downstream", lambda t: _rep(t, "specs/002-system-architecture/traceability/downstream-specification-matrix.md", "| `SPEC-003`", "| `REMOVED`"), "Downstream specs missing"),
        ("11_unknown_downstream", lambda t: _rep(t, "specs/002-system-architecture/traceability/downstream-specification-matrix.md", "| `SPEC-010` |", "| `SPEC-999` |"), "Unknown specs"),
        ("12_wrong_spec_version", lambda t: _rep(t, "specs/002-system-architecture/traceability/downstream-specification-matrix.md", "| `SPEC-003` | `v0.1.0`", "| `SPEC-003` | `v9.9.0`"), "version mismatch"),
        ("13_invalid_adr_ref", lambda t: _rep(t, "specs/002-system-architecture/spec.md", "`ADR-005`", "`ADR-999`"), "invalid ADR reference ADR-999"),
        ("14_unauthorized_adr_status", lambda t: _rep(t, "docs/adr/ADR-001-monorepo-modular-monolith.md", "**Status:** Accepted (Conditional)", "**Status:** Proposed"), "expected Phase D status"),
        ("15_invalid_risk_ref", lambda t: _rep(t, "specs/002-system-architecture/architecture/commercial-architecture.md", "`ARCH-RISK-006`", "`ARCH-RISK-999`"), "invalid risk reference ARCH-RISK-999"),
        ("16_missing_arch_doc", lambda t: (t / "specs/002-system-architecture/architecture/system-context.md").unlink(), "Missing SPEC-002 deliverable"),
        ("17_broken_link", lambda t: _rep(t, "specs/002-system-architecture/spec.md", "./research/technology-comparison.md", "./research/nonexistent.md"), "Broken link"),
        ("18_oversized_file", lambda t: (t / "specs/002-system-architecture/plan.md").write_text("\n".join(["line"] * 1005), encoding="utf-8"), "Oversized SPEC-002 file"),
        ("19_invalid_branch_or_reg", lambda t: _rep(t, "docs/releases/SPECIFICATION_REGISTER.md", "`SPEC-003`", "`SPEC-998`"), "Unknown specs"),
        ("20_broken_spec001_invariant", lambda t: _rep(t, "specs/001-product-specification/modules/MOD-01-account-management.md", "MOD-01-FEAT-004", "MOD-01-FEAT-999"), "SPEC-001 invariant error"),
        ("21_wrong_ai_gateway_spec", lambda t: _rep(t, "specs/002-system-architecture/traceability/module-architecture-matrix.md", "| `MOD-26` | `ai_governance` (ZDR gateway, ledger, DPA) | AI provenance ledger | `.../ai-governance` | `BR-026` fail-closed ZDR; `pytest` | `SPEC-020`, `050` |", "| `MOD-26` | `ai_governance` (ZDR gateway, ledger, DPA) | AI provenance ledger | `.../ai-governance` | `BR-026` fail-closed ZDR; `pytest` | `SPEC-033`, `050` |"), "MOD-26: must map to canonical SPEC-020"),
        ("22_wrong_billing_spec", lambda t: _rep(t, "specs/002-system-architecture/traceability/module-architecture-matrix.md", "`SPEC-056`, `057`", "`SPEC-052`, `057`"), "MOD-33: must map to canonical SPEC-056"),
        ("23_wrong_backup_spec", lambda t: _rep(t, "specs/002-system-architecture/traceability/downstream-specification-matrix.md", "Backup/DR Drills", "Custom Policy Only"), "SPEC-065: missing canonical Backup and recovery ownership"),
        ("24_wrong_worker_spec", lambda t: _rep(t, "specs/002-system-architecture/traceability/downstream-specification-matrix.md", "Celery+Valkey+OTel+Notifications", "Dashboard+UI+Notifications"), "SPEC-015: missing canonical Worker foundation ownership"),
        ("25_wrong_release_version_ownership", lambda t: _rep(t, "specs/002-system-architecture/traceability/downstream-specification-matrix.md", "| `SPEC-010` | `v0.1.0` |", "| `SPEC-010` | `v0.2.0` |"), "SPEC-010: version mismatch"),
        ("26_missing_approval_record", lambda t: (t / "specs/002-system-architecture/decisions.md").write_text((t / "specs/002-system-architecture/decisions.md").read_text(encoding="utf-8").replace("Product Owner", "Unapproved"), encoding="utf-8"), "missing Phase D Product Owner approval record"),
        ("27_falsely_completed_runtime_verification", lambda t: _rep(t, "specs/002-system-architecture/acceptance-criteria.md", "| `SPEC-002-AC-006` | **Tenant Isolation Design** | `SPEC-002-AR-005` | `pytest` isolation suite | `SET LOCAL search_path`, `shipproof_app` role, Tenant A vs B = `0` leaks | `Deferred (Runtime)` |", "| `SPEC-002-AC-006` | **Tenant Isolation Design** | `SPEC-002-AR-005` | `pytest` isolation suite | `SET LOCAL search_path`, `shipproof_app` role, Tenant A vs B = `0` leaks | `Verified (Runtime)` |"), "must remain Deferred"),
    ]

    test_00_positive_control()
    print("PASS: test_00_positive_control")
    for name, fn, msg in cases:
        _expect_fail(fn, msg, name)
        print(f"PASS: test_{name}")
    print(f"All {len(cases) + 1} SPEC-002 controlled fixture tests passed (1 positive + {len(cases)} negative).")
    return 0


def _rep(root: Path, rel: str, old: str, new: str) -> None:
    p = root / rel
    txt = p.read_text(encoding="utf-8")
    assert old in txt, f"Test setup bug: {old!r} not in {rel}"
    p.write_text(txt.replace(old, new, 1), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
