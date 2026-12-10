#!/usr/bin/env python3
"""Structural verification script for SPEC-004 (Local Docker Infrastructure)."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_SPEC_004_FILES = [
    "compose.yaml",
    "infra/seaweedfs/s3config.json",
    ".env.example",
    "scripts/verify_infra_smoke.py",
    "scripts/verify_linux_repro.sh",
    "specs/004-local-infrastructure/spec.md",
    "specs/004-local-infrastructure/research.md",
    "specs/004-local-infrastructure/plan.md",
    "specs/004-local-infrastructure/tasks.md",
    "specs/004-local-infrastructure/decisions.md",
    "specs/004-local-infrastructure/acceptance-criteria.md",
    "specs/004-local-infrastructure/verification.md",
    "specs/004-local-infrastructure/quickstart.md",
]

REQUIRED_ENV_KEYS = (
    "POSTGRES_USER=",
    "POSTGRES_PASSWORD=",
    "POSTGRES_DB=",
    "POSTGRES_PORT=",
    "DATABASE_URL=",
    "VALKEY_PASSWORD=",
    "VALKEY_PORT=",
    "VALKEY_URL=",
    "S3_ENDPOINT_URL=",
    "S3_REGION=",
    "S3_BUCKET=",
    "S3_ACCESS_KEY_ID=",
    "S3_SECRET_ACCESS_KEY=",
    "S3_PORT=",
)


def validate_spec_004(root: Path = ROOT) -> list[str]:
    """Validate SPEC-004 files, loopback bindings, S3 auth config, and env template."""
    errors: list[str] = []
    for rel in REQUIRED_SPEC_004_FILES:
        if not (root / rel).is_file():
            errors.append(f"Missing SPEC-004 file: {rel}")
    if errors:
        return errors

    compose_text = (root / "compose.yaml").read_text(encoding="utf-8")
    for svc in ("postgres:", "valkey:", "seaweedfs:", "shipproof-internal"):
        if svc not in compose_text:
            errors.append(f"compose.yaml missing '{svc}'")

    port_lines = re.findall(r'^\s*-\s*"([^"]+)"', compose_text, re.M)
    for binding in port_lines:
        if ":" in binding and not binding.startswith("127.0.0.1:"):
            errors.append(f"Non-loopback port binding in compose.yaml: {binding}")
    if not any("127.0.0.1:${POSTGRES_PORT:-15432}:5432" in b for b in port_lines):
        errors.append("compose.yaml missing configurable 127.0.0.1:${POSTGRES_PORT:-15432}:5432 binding")

    env_text = (root / ".env.example").read_text(encoding="utf-8")
    for key in REQUIRED_ENV_KEYS:
        if key not in env_text:
            errors.append(f".env.example missing {key.rstrip('=')}")
    if "POSTGRES_PORT=15432" not in env_text:
        errors.append(".env.example should default POSTGRES_PORT=15432")

    s3_cfg = json.loads((root / "infra/seaweedfs/s3config.json").read_text(encoding="utf-8"))
    identities = s3_cfg.get("identities", [])
    if not identities or any(i.get("name") == "anonymous" for i in identities):
        errors.append("infra/seaweedfs/s3config.json must define authenticated non-anonymous identities")

    pkg = json.loads((root / "package.json").read_text(encoding="utf-8"))
    scripts = pkg.get("scripts", {})
    for sname in ("infra:up", "infra:down", "infra:ps", "infra:logs", "infra:smoke"):
        if sname not in scripts:
            errors.append(f"package.json missing script: {sname}")

    return errors


def main() -> int:
    errors = validate_spec_004(ROOT)
    print(f"SPEC-004 structural validation errors: {len(errors)}")
    for err in errors:
        print(f"ERROR: {err}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
