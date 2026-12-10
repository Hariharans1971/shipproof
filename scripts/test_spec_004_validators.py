#!/usr/bin/env python3
"""Controlled fixture tests for SPEC-004 structural validator."""

from __future__ import annotations

import shutil
import tempfile
from pathlib import Path

from verify_spec_004 import REQUIRED_SPEC_004_FILES, validate_spec_004

ROOT = Path(__file__).resolve().parent.parent


def _copy_fixture(dst: Path) -> None:
    for rel in [*REQUIRED_SPEC_004_FILES, "package.json"]:
        target = dst / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, target)


def test_valid_spec_004_passes() -> None:
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _copy_fixture(repo)
        assert validate_spec_004(repo) == []


def test_non_loopback_port_fails() -> None:
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _copy_fixture(repo)
        compose = repo / "compose.yaml"
        compose.write_text(
            compose.read_text(encoding="utf-8").replace("127.0.0.1:${VALKEY_PORT:-6379}:6379", "0.0.0.0:6379:6379"),
            encoding="utf-8",
        )
        errs = validate_spec_004(repo)
        assert any("Non-loopback port binding" in e for e in errs)


def test_missing_file_fails() -> None:
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td)
        _copy_fixture(repo)
        (repo / "infra/seaweedfs/s3config.json").unlink()
        errs = validate_spec_004(repo)
        assert any("Missing SPEC-004 file: infra/seaweedfs/s3config.json" in e for e in errs)


def main() -> int:
    test_valid_spec_004_passes()
    test_non_loopback_port_fails()
    test_missing_file_fails()
    print("All SPEC-004 validator fixture tests passed (3/3).")
    return 0


if __name__ == "__main__":
    import sys

    sys.exit(main())
