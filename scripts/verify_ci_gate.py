#!/usr/bin/env python3
"""Evaluate aggregate CI gate outcomes with strict skip and failure protection."""

from __future__ import annotations

import json
import os
import sys


def evaluate_gate(
    results: dict[str, str],
    event_name: str,
    base_ref: str,
) -> list[str]:
    """Return errors if any required job failed, was cancelled, or skipped unexpectedly."""
    errors: list[str] = []
    always_required = (
        "governance",
        "quality-and-tests",
        "contracts-parity",
        "infra-smoke",
        "security",
        "windows-compat",
    )
    for job in always_required:
        status = results.get(job)
        if status != "success":
            errors.append(f"Required job '{job}' did not succeed (result={status!r})")

    is_main_pr = event_name == "pull_request" and base_ref == "main"
    rel_status = results.get("release-source-gate")
    if is_main_pr:
        if rel_status != "success":
            errors.append(
                f"Required main-PR job 'release-source-gate' did not succeed (result={rel_status!r})"
            )
    elif rel_status not in ("skipped", "success"):
        errors.append(
            f"Unexpected status for 'release-source-gate' on non-main PR: {rel_status!r}"
        )
    return errors


def main() -> int:
    raw = os.environ.get("CI_NEED_RESULTS", "{}")
    results = json.loads(raw)
    event_name = os.environ.get("GITHUB_EVENT_NAME", "")
    base_ref = os.environ.get("GITHUB_BASE_REF", "")
    errors = evaluate_gate(results, event_name, base_ref)
    for err in errors:
        print(f"ERROR: {err}")
    if not errors:
        print("PASS: All required CI jobs succeeded; aggregate gate passed.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
