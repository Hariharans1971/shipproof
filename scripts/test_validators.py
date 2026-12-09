#!/usr/bin/env python3
"""Controlled negative-fixture tests for SPEC-001 documentation validator."""

from __future__ import annotations

import shutil
import sys
import tempfile
from pathlib import Path

from verify_spec_001 import validate_spec_001

ROOT = Path(__file__).resolve().parent.parent


def _copy_spec_tree(tmp: Path) -> None:
    shutil.copytree(ROOT / "specs/001-product-specification", tmp / "specs/001-product-specification")
    (tmp / "docs/releases").mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "docs/releases/SPECIFICATION_REGISTER.md", tmp / "docs/releases/SPECIFICATION_REGISTER.md")


def test_detects_unknown_spec_and_invalid_release() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_spec_tree(tmp)
        fi = tmp / "specs/001-product-specification/product/feature-inventory.md"
        txt = fi.read_text(encoding="utf-8")
        txt = txt.replace("`SPEC-014` | `v0.1.0`", "`SPEC-999` | `v9.9.0`", 1)
        fi.write_text(txt, encoding="utf-8")
        errs, _ = validate_spec_001(tmp)
        assert any("SPEC-999" in e for e in errs), f"Failed to detect unknown SPEC-999: {errs}"
        assert any("v9.9.0" in e for e in errs), f"Failed to detect invalid release v9.9.0: {errs}"


def test_detects_duplicate_fr_and_missing_fr_ref() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_spec_tree(tmp)
        fr_core = tmp / "specs/001-product-specification/product/feature-requirements-core.md"
        txt = fr_core.read_text(encoding="utf-8")
        txt = txt.replace("`SPEC-001-FR-036`", "`SPEC-001-FR-001`", 1)
        fr_core.write_text(txt, encoding="utf-8")
        errs, _ = validate_spec_001(tmp)
        assert any("Duplicate FR definition: SPEC-001-FR-001" in e for e in errs), errs
        assert any("missing FR SPEC-001-FR-036" in e for e in errs), errs


def test_detects_orphan_feature() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        _copy_spec_tree(tmp)
        mod01 = tmp / "specs/001-product-specification/modules/MOD-01-account-management.md"
        txt = mod01.read_text(encoding="utf-8").replace("MOD-01-FEAT-004", "MOD-01-FEAT-999")
        mod01.write_text(txt, encoding="utf-8")
        errs, _ = validate_spec_001(tmp)
        assert any("MOD-01-FEAT-999" in e for e in errs), errs


def main() -> int:
    tests = [
        test_detects_unknown_spec_and_invalid_release,
        test_detects_duplicate_fr_and_missing_fr_ref,
        test_detects_orphan_feature,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}")
    print(f"All {len(tests)} controlled validator fixture tests passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
