#!/usr/bin/env python3
"""Verify Git repository completeness across working, staged, and committed trees."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from verify_governance import REQUIRED_FILES as GOV_REQUIRED_FILES
from verify_spec_002 import REQUIRED_ARCH, REQUIRED_CORE, REQUIRED_SUPPORT
from verify_spec_003 import REQUIRED_CORE as S3_CORE, REQUIRED_SUBDOCS as S3_SUBDOCS
from verify_spec_005 import REQUIRED_SPEC_005_DOCS

ROOT = Path(__file__).resolve().parent.parent

SPEC_001_REQUIRED = [
    f"specs/001-product-specification/{name}"
    for name in (
        "spec.md",
        "research.md",
        "plan.md",
        "tasks.md",
        "decisions.md",
        "acceptance-criteria.md",
        "verification.md",
        "product/feature-inventory.md",
        "product/feature-requirements-core.md",
        "product/feature-requirements-assurance.md",
        "product/feature-requirements-delivery.md",
        "product/feature-requirements-governance.md",
    )
]

ADR_REQUIRED = [
    "docs/adr/ADR-001-monorepo-modular-monolith.md",
    "docs/adr/ADR-002-postgresql-schema-per-tenant.md",
    "docs/adr/ADR-003-clerk-auth-server-rbac.md",
    "docs/adr/ADR-004-provider-independent-ai-gateway.md",
    "docs/adr/ADR-005-private-s3-object-storage.md",
]

SPEC_002_REQUIRED = [
    f"specs/002-system-architecture/{rel}"
    for rel in (REQUIRED_CORE + [f"architecture/{x}" for x in REQUIRED_ARCH] + REQUIRED_SUPPORT)
]

SPEC_003_REQUIRED = [
    f"specs/003-monorepo-foundation/{rel}"
    for rel in (
        S3_CORE
        + S3_SUBDOCS
        + [
            "audit/audit-plan.md",
            "audit/finding-register.md",
            "audit/phase-c-audit-report.md",
            "audit/phase-d-decision-docket.md",
            "audit/correction-log.md",
            "audit/residual-risk-register.md",
        ]
    )
]


SPEC_004_REQUIRED = [
    f"specs/004-local-infrastructure/{name}"
    for name in (
        "spec.md",
        "research.md",
        "plan.md",
        "tasks.md",
        "decisions.md",
        "acceptance-criteria.md",
        "verification.md",
        "quickstart.md",
    )
]


SPEC_005_REQUIRED = [f"specs/005-ci-quality-gates/{rel}" for rel in REQUIRED_SPEC_005_DOCS]


def get_required_inventory(present_paths: set[str] | None = None) -> list[str]:
    """Return deduplicated required repository document paths (ref-aware for SPEC-003+)."""
    ordered = GOV_REQUIRED_FILES + ADR_REQUIRED + SPEC_001_REQUIRED + SPEC_002_REQUIRED
    include_spec003 = present_paths is None or any(
        p.startswith("specs/003-monorepo-foundation/") for p in present_paths
    )
    if include_spec003:
        ordered = ordered + SPEC_003_REQUIRED
    include_spec004 = present_paths is None or any(
        p.startswith("specs/004-local-infrastructure/") for p in present_paths
    )
    if include_spec004:
        ordered = ordered + SPEC_004_REQUIRED
    include_spec005 = present_paths is None or any(
        p.startswith("specs/005-ci-quality-gates/") for p in present_paths
    )
    if include_spec005:
        ordered = ordered + SPEC_005_REQUIRED
    return list(dict.fromkeys(ordered))


def _run_git(root: Path, args: list[str], stdin_text: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(root), *args],
        input=stdin_text,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def _local_spec_and_doc_mds(root: Path) -> set[str]:
    found: set[str] = set()
    for base in ("specs", "docs"):
        base_dir = root / base
        if base_dir.is_dir():
            for p in base_dir.rglob("*.md"):
                found.add(p.relative_to(root).as_posix())
    return found


def validate_repo_completeness(
    root: Path = ROOT,
    mode: str = "working",
    ref: str = "HEAD",
) -> tuple[list[str], dict[str, int]]:
    """Validate required document presence and Git tracking for working, staged, or committed mode."""
    if mode not in {"working", "staged", "committed"}:
        raise ValueError(f"Unsupported mode: {mode!r}")

    errors: list[str] = []
    required = get_required_inventory()
    local_mds = _local_spec_and_doc_mds(root)
    local_spec002_mds = {p for p in local_mds if p.startswith("specs/002-system-architecture/")}

    has_git = (root / ".git").exists()
    if mode in {"staged", "committed"} and not has_git:
        errors.append(f"Mode '{mode}' requires a Git repository at {root}")
        return errors, {"required_count": len(required), "spec002_fs_md": len(local_spec002_mds)}

    # 1. Detect ignored specification/documentation files and ignored required paths
    if has_git:
        ign_scan = _run_git(root, ["ls-files", "--others", "--ignored", "--exclude-standard", "--", "specs", "docs"])
        if ign_scan.returncode != 0:
            errors.append(f"git ls-files ignored scan failed: {ign_scan.stderr.strip()}")
        else:
            for line in sorted(ln.strip() for ln in ign_scan.stdout.splitlines() if ln.strip()):
                if line.endswith(".md"):
                    errors.append(f"Ignored specification/documentation file: {line}")

        chk_ign = _run_git(root, ["check-ignore", "--no-index", *required])
        if chk_ign.returncode not in (0, 1):
            errors.append(f"git check-ignore failed: {chk_ign.stderr.strip()}")
        else:
            for line in sorted(ln.strip() for ln in chk_ign.stdout.splitlines() if ln.strip()):
                errors.append(f"Required document matched by .gitignore: {line}")

    target_spec002_count = len(local_spec002_mds)

    # 2. Mode-specific inventory and completeness checks
    if mode == "working":
        for rel in required:
            if not (root / rel).is_file():
                errors.append(f"Missing required document on disk: {rel}")

    elif mode == "staged":
        idx_res = _run_git(root, ["ls-files", "--cached"])
        if idx_res.returncode != 0:
            errors.append(f"git ls-files --cached failed: {idx_res.stderr.strip()}")
            return errors, {"required_count": len(required), "spec002_fs_md": len(local_spec002_mds)}
        indexed = {ln.strip() for ln in idx_res.stdout.splitlines() if ln.strip()}
        target_spec002_count = sum(
            1 for p in indexed if p.startswith("specs/002-system-architecture/") and p.endswith(".md")
        )
        for rel in required:
            if rel not in indexed:
                errors.append(f"Required document missing from Git staging index: {rel}")
            elif not (root / rel).is_file():
                errors.append(f"Required document staged for deletion or missing on disk: {rel}")
        for rel in sorted(local_mds - indexed):
            errors.append(f"Local document absent from Git index (unstaged or ignored): {rel}")

    elif mode == "committed":
        tree_res = _run_git(root, ["ls-tree", "-r", "--name-only", ref])
        if tree_res.returncode != 0:
            errors.append(f"git ls-tree {ref} failed: {tree_res.stderr.strip()}")
            return errors, {"required_count": len(required), "spec002_fs_md": len(local_spec002_mds)}
        committed = {ln.strip() for ln in tree_res.stdout.splitlines() if ln.strip()}
        required = get_required_inventory(committed)
        target_spec002_count = sum(
            1 for p in committed if p.startswith("specs/002-system-architecture/") and p.endswith(".md")
        )
        for rel in required:
            if rel not in committed:
                errors.append(f"Required document missing from committed tree '{ref}': {rel}")

    counts = {
        "required_count": len(required),
        "spec002_fs_md": len(local_spec002_mds),
        "spec002_target_md": target_spec002_count,
    }
    return errors, counts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify ShipProof repository document completeness.")
    parser.add_argument(
        "--mode",
        choices=("working", "staged", "committed"),
        default="working",
        help="Validation target: working filesystem, staged Git index, or committed Git tree.",
    )
    parser.add_argument(
        "--ref",
        default="HEAD",
        help="Git tree/commit reference for --mode committed (default: HEAD).",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="Repository root directory to inspect (default: project root).",
    )
    args = parser.parse_args(argv)

    errors, counts = validate_repo_completeness(args.root.resolve(), mode=args.mode, ref=args.ref)
    print(f"Repository completeness mode: {args.mode}" + (f" (ref={args.ref})" if args.mode == "committed" else ""))
    print(f"Required inventory documents: {counts['required_count']}")
    print(f"SPEC-002 filesystem Markdown files: {counts['spec002_fs_md']}")
    if "spec002_target_md" in counts and args.mode != "working":
        print(f"SPEC-002 {args.mode} Markdown files: {counts['spec002_target_md']}")
    for err in errors:
        print(f"ERROR: {err}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
