#!/usr/bin/env python3
"""Structural, workflow, and traceability verification for SPEC-005."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_SPEC_005_DOCS = [
    "spec.md",
    "research.md",
    "plan.md",
    "tasks.md",
    "decisions.md",
    "acceptance-criteria.md",
    "quickstart.md",
    "verification.md",
    "quality-gate-matrix.md",
    "security-gate-matrix.md",
    "toolchain-compatibility-matrix.md",
    "branch-protection-plan.md",
    "requirement-traceability.md",
]

REQUIRED_CI_JOBS = (
    "governance",
    "quality-and-tests",
    "contracts-parity",
    "infra-smoke",
    "security",
    "windows-compat",
    "release-source-gate",
    "ci-gate",
)


def validate_workflow_file(root: Path) -> list[str]:
    """Validate .github/workflows/ci.yml security, SHA pinning, and job invariants."""
    errors: list[str] = []
    wf = root / ".github/workflows/ci.yml"
    if not wf.is_file():
        return ["Missing .github/workflows/ci.yml"]

    text = wf.read_text(encoding="utf-8")
    if "pull_request_target" in text:
        errors.append("Unsafe pull_request_target trigger detected in ci.yml")
    if "permissions:\n  contents: read" not in text:
        errors.append("ci.yml must enforce top-level 'permissions: contents: read'")
    if "cancel-in-progress: true" not in text:
        errors.append("ci.yml must configure concurrency cancel-in-progress: true")

    for job in REQUIRED_CI_JOBS:
        if f"\n  {job}:" not in text:
            errors.append(f"ci.yml missing required job: {job}")

    if text.count("timeout-minutes:") < len(REQUIRED_CI_JOBS):
        errors.append("ci.yml must define timeout-minutes on every required job")
    if "${{ github.head_ref }}" in text and "HEAD_REF: ${{ github.head_ref }}" not in text:
        errors.append("Untrusted github.head_ref must be passed via env:, not interpolated in run:")
    if re.search(r"run:.*\$\{\{\s*github\.head_ref", text):
        errors.append("Untrusted github.head_ref interpolated directly in run: block")

    uses_lines = re.findall(r"uses:\s*([^\s#]+)", text)
    sha_pin_re = re.compile(r"^[^@]+@[0-9a-f]{40}$")
    for ref in uses_lines:
        if not sha_pin_re.match(ref):
            errors.append(f"External action not pinned to full 40-char SHA: {ref}")

    if not (root / ".github/dependabot.yml").is_file():
        errors.append("Missing .github/dependabot.yml")
    if not (root / ".coderabbit.yaml").is_file():
        errors.append("Missing .coderabbit.yaml")

    if "curl " in text or "wget " in text:
        errors.append("Direct curl/wget binary downloads are disallowed in ci.yml; use install_verified_scanner.py")

    manifest_path = root / "scripts/scanner-integrity-manifest.json"
    if not manifest_path.is_file():
        errors.append("Missing scripts/scanner-integrity-manifest.json")
    else:
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            scanners = manifest.get("scanners", {})
            sha_re = re.compile(r"^[0-9a-f]{64}$")
            for tool in ("actionlint", "gitleaks", "osv-scanner"):
                entry = scanners.get(tool)
                if not isinstance(entry, dict) or not sha_re.match(str(entry.get("sha256", ""))):
                    errors.append(f"Scanner {tool!r} missing valid 64-char sha256 in scanner-integrity-manifest.json")
                if f"--tool {tool}" not in text:
                    errors.append(f"ci.yml must install {tool!r} via install_verified_scanner.py")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in scanner-integrity-manifest.json: {exc}")
    return errors


def validate_spec_005(root: Path = ROOT) -> list[str]:
    """Validate SPEC-005 specification artifacts, CI workflow, IDs, and task DAG."""
    errors: list[str] = []
    spec_dir = root / "specs/005-ci-quality-gates"
    for rel in REQUIRED_SPEC_005_DOCS:
        if not (spec_dir / rel).is_file():
            errors.append(f"Missing SPEC-005 deliverable: {rel}")
    if errors:
        return errors

    spec_text = (spec_dir / "spec.md").read_text(encoding="utf-8")
    frs = re.findall(r"^\|\s*`(SPEC-005-FR-\d{3})`", spec_text, re.M)
    nfrs = re.findall(r"^\|\s*`(SPEC-005-NFR-\d{3})`", spec_text, re.M)
    if len(frs) != len(set(frs)):
        errors.append("Duplicate SPEC-005-FR IDs in spec.md")
    if len(set(frs)) != 14:
        errors.append(f"Expected 14 SPEC-005-FR IDs, found {len(set(frs))}")
    if len(set(nfrs)) != 8:
        errors.append(f"Expected 8 SPEC-005-NFR IDs, found {len(set(nfrs))}")

    ac_text = (spec_dir / "acceptance-criteria.md").read_text(encoding="utf-8")
    acs = re.findall(r"`(SPEC-005-AC-\d{3})`", ac_text)
    if len(set(acs)) != 12:
        errors.append(f"Expected 12 SPEC-005-AC IDs, found {len(set(acs))}")

    tasks_text = (spec_dir / "tasks.md").read_text(encoding="utf-8")
    tasks: dict[str, list[str]] = {}
    for line in tasks_text.splitlines():
        m = re.match(
            r"^- \[[ x]\] \*\*(SPEC-005-TASK-\d{3}):?\*\*(?: \*\(depends on ([^)]+)\)\*)?:?",
            line,
        )
        if m:
            tid, deps_raw = m.groups()
            deps = re.findall(r"TASK-\d{3}", deps_raw or "")
            tasks[tid] = [f"SPEC-005-{d}" for d in deps]
    if len(tasks) != 9:
        errors.append(f"Expected 9 SPEC-005-TASK IDs, found {len(tasks)}")

    state: dict[str, int] = {}

    def dfs(node: str) -> None:
        state[node] = 1
        for dep in tasks.get(node, []):
            if dep not in tasks:
                errors.append(f"{node} depends on unknown {dep}")
            elif state.get(dep, 0) == 1:
                errors.append(f"Task dependency cycle involving {node} -> {dep}")
            elif state.get(dep, 0) == 0:
                dfs(dep)
        state[node] = 2

    for tid in tasks:
        if state.get(tid, 0) == 0:
            dfs(tid)

    errors.extend(validate_workflow_file(root))

    spec002_dir = root / "specs/002-system-architecture"
    if spec002_dir.is_dir():
        s2_count = len(list(spec002_dir.rglob("*.md")))
        if s2_count != 98:
            errors.append(f"Expected 98 preserved SPEC-002 docs, found {s2_count}")

    return errors


def main() -> int:
    errors = validate_spec_005(ROOT)
    print(f"SPEC-005 specification validation errors: {len(errors)}")
    for err in errors:
        print(f"ERROR: {err}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
