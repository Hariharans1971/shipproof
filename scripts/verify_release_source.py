#!/usr/bin/env python3
"""Validate PR release-source and INC-001 ancestry/completeness rules for main."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

from verify_repo_completeness import validate_repo_completeness

ROOT = Path(__file__).resolve().parent.parent
RELEASE_BRANCH_RE = re.compile(r"^release/\d+\.\d+\.\d+$")
HOTFIX_BRANCH_RE = re.compile(r"^hotfix/.+$")


def _git(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def _resolve_ref(root: Path, ref: str) -> str:
    if _git(root, "rev-parse", "--verify", ref).returncode == 0:
        return ref
    remote_ref = f"origin/{ref}"
    if _git(root, "rev-parse", "--verify", remote_ref).returncode == 0:
        return remote_ref
    return ref


def validate_release_source(
    root: Path,
    head_ref: str,
    base_ref: str = "main",
    head_commit: str = "HEAD",
    develop_ref: str = "origin/develop",
) -> list[str]:
    """Validate source branch, ancestry (supporting squash-merges/reverts), and completeness."""
    errors: list[str] = []
    if base_ref != "main":
        return errors

    is_release = bool(RELEASE_BRANCH_RE.match(head_ref))
    is_hotfix = bool(HOTFIX_BRANCH_RE.match(head_ref))
    if not (is_release or is_hotfix):
        errors.append(
            f"PRs targeting 'main' must originate from release/<semver> or hotfix/*, got {head_ref!r}"
        )

    resolved_base = _resolve_ref(root, base_ref)
    resolved_develop = _resolve_ref(root, develop_ref)

    if is_release:
        anc = _git(root, "merge-base", "--is-ancestor", resolved_develop, head_commit)
        if anc.returncode != 0:
            errors.append(
                f"Release candidate {head_commit!r} is not descended from {resolved_develop!r}"
            )
    elif is_hotfix:
        anc_main = _git(root, "merge-base", "--is-ancestor", resolved_base, head_commit)
        anc_dev = _git(root, "merge-base", "--is-ancestor", resolved_develop, head_commit)
        if anc_main.returncode != 0 and anc_dev.returncode != 0:
            errors.append(
                f"Hotfix {head_commit!r} is not descended from {resolved_base!r} or {resolved_develop!r}"
            )

    comp_errors, _comp_stats = validate_repo_completeness(root=root, mode="committed", ref=head_commit)
    errors.extend(comp_errors)

    diff_check = _git(root, "diff", "--name-status", f"{resolved_base}...{head_commit}")
    if diff_check.returncode != 0:
        errors.append(
            f"Unable to compare release candidate against {resolved_base!r}: {diff_check.stderr.strip()}"
        )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate ShipProof main release source.")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--head-ref", required=True)
    parser.add_argument("--base-ref", default="main")
    parser.add_argument("--head-commit", default="HEAD")
    parser.add_argument("--develop-ref", default="origin/develop")
    args = parser.parse_args()

    errors = validate_release_source(
        root=args.root,
        head_ref=args.head_ref,
        base_ref=args.base_ref,
        head_commit=args.head_commit,
        develop_ref=args.develop_ref,
    )
    for err in errors:
        print(f"ERROR: {err}")
    if not errors:
        print(f"PASS: Release source '{args.head_ref}' validated for '{args.base_ref}'.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
