#!/usr/bin/env python3
"""Verify SPEC-003 Monorepo Foundation documentation structure, traceability, and DAG invariants."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from verify_spec_002 import validate_spec_002

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_CORE = [
    "spec.md",
    "research.md",
    "plan.md",
    "tasks.md",
    "decisions.md",
    "quickstart.md",
    "acceptance-criteria.md",
    "verification.md",
]

REQUIRED_SUBDOCS = [
    "contracts/health-api.md",
    "contracts/error-contract.md",
    "contracts/shared-package-interfaces.md",
    "contracts/task-runner-contract.md",
    "architecture/directory-structure.md",
    "architecture/package-boundaries.md",
    "architecture/python-package-layout.md",
    "architecture/task-dependency-graph.md",
    "architecture/walking-skeleton.md",
    "testing/test-plan.md",
    "testing/verification-matrix.md",
    "traceability/requirement-task-matrix.md",
    "checklists/research-completeness.md",
    "checklists/requirements.md",
    "checklists/security.md",
    "checklists/testing.md",
    "checklists/implementation-readiness.md",
    "research/phase-a1-compatibility-report.md",
    "research/toolchain-baseline.md",
    "research/decision-docket.md",
    "audit/audit-plan.md",
    "audit/finding-register.md",
    "audit/phase-c-audit-report.md",
    "audit/phase-c1-reconciliation-report.md",
    "audit/phase-d-decision-docket.md",
    "audit/phase-d-ratification-report.md",
    "audit/implementation-baseline.md",
    "audit/phase-e1-compatibility-resolution.md",
    "audit/phase-ef-runtime-verification-report.md",
    "audit/phase-f1-closure-report.md",
    "audit/correction-log.md",
    "audit/residual-risk-register.md",
]


def _has_cycle(graph: dict[str, list[str]]) -> bool:
    state: dict[str, int] = {}

    def dfs(node: str) -> bool:
        s = state.get(node, 0)
        if s == 1:
            return True
        if s == 2:
            return False
        state[node] = 1
        for nxt in graph.get(node, []):
            if dfs(nxt):
                return True
        state[node] = 2
        return False

    return any(dfs(n) for n in graph)


def _reachable(graph: dict[str, list[str]], start: str) -> set[str]:
    seen: set[str] = set()
    stack = list(graph.get(start, []))
    while stack:
        cur = stack.pop()
        if cur not in seen:
            seen.add(cur)
            stack.extend(graph.get(cur, []))
    return seen


def validate_spec_003(root: Path = ROOT) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    spec3 = root / "specs/003-monorepo-foundation"

    # 0. Preserve SPEC-001 & SPEC-002 invariants
    s2_errors, s2_counts = validate_spec_002(root)
    if s2_errors:
        errors.extend([f"SPEC-002 invariant error: {e}" for e in s2_errors])
    if s2_counts.get("md_files") != 98:
        errors.append(f"SPEC-002 preserved Markdown file drift: expected 98, found {s2_counts.get('md_files')}")

    # 1. Required deliverables
    for rel in REQUIRED_CORE + REQUIRED_SUBDOCS:
        if not (spec3 / rel).is_file():
            errors.append(f"Missing SPEC-003 deliverable: {rel}")

    # 2. Line ceiling and internal links
    link_re = re.compile(r"\[[^\]]+\]\((\.\.?/[^)#\s]+|\./[^)#\s]+)(?:#[^)\s]+)?\)")
    md_files = sorted(spec3.rglob("*.md")) if spec3.is_dir() else []
    for p in md_files:
        text = p.read_text(encoding="utf-8")
        if len(text.splitlines()) >= 1000:
            errors.append(f"Oversized SPEC-003 file (>=1000 lines): {p.relative_to(root)}")
        for m in link_re.finditer(text):
            if not (p.parent / m.group(1)).resolve().exists():
                errors.append(f"Broken link in {p.relative_to(root)}: {m.group(1)}")

    # 3. Lifecycle & downstream ownership checks in spec.md
    spec_text = (spec3 / "spec.md").read_text(encoding="utf-8") if (spec3 / "spec.md").is_file() else ""
    status_m = re.search(r"^\-\s*\*\*Status:\*\*\s*`([^`]+)`", spec_text, re.M)
    if not status_m or any(bad in status_m.group(1) for bad in ("Implemented", "Released", "Merged")):
        errors.append("Invalid or premature lifecycle status in spec.md")
    if "Non-Goals & Explicit Downstream Exclusions" not in spec_text or "SPEC-004" not in spec_text:
        errors.append("Missing downstream specification exclusions in spec.md")

    # 4. Unique FRs (14), NFRs (8), ACs (20)
    frs = re.findall(r"^\|\s*`(SPEC-003-FR-\d{3})`\s*\|", spec_text, re.M)
    nfrs = re.findall(r"^\|\s*`(SPEC-003-NFR-\d{3})`\s*\|", spec_text, re.M)
    if len(frs) != len(set(frs)):
        errors.append("Duplicate SPEC-003-FR-XXX IDs in spec.md")
    if len(nfrs) != len(set(nfrs)):
        errors.append("Duplicate SPEC-003-NFR-XXX IDs in spec.md")
    if len(frs) != 14:
        errors.append(f"Expected 14 SPEC-003-FR-XXX in spec.md, found {len(frs)}")
    if len(nfrs) != 8:
        errors.append(f"Expected 8 SPEC-003-NFR-XXX in spec.md, found {len(nfrs)}")

    ac_text = (spec3 / "acceptance-criteria.md").read_text(encoding="utf-8") if (spec3 / "acceptance-criteria.md").is_file() else ""
    acs = re.findall(r"^\|\s*`(SPEC-003-AC-\d{3})`\s*\|", ac_text, re.M)
    if len(acs) != len(set(acs)):
        errors.append("Duplicate SPEC-003-AC-XXX IDs in acceptance-criteria.md")
    if len(acs) != 20:
        errors.append(f"Expected 20 SPEC-003-AC-XXX in acceptance-criteria.md, found {len(acs)}")

    # 5. Requirement-to-task traceability matrix coverage & unknown req refs
    valid_reqs = set(frs + nfrs)
    trace_path = spec3 / "traceability/requirement-task-matrix.md"
    trace_text = trace_path.read_text(encoding="utf-8") if trace_path.is_file() else ""
    traced_reqs = set(re.findall(r"^\|\s*`(SPEC-003-(?:FR|NFR)-\d{3})`\s*\|", trace_text, re.M))
    for req_id in valid_reqs:
        if req_id not in traced_reqs:
            errors.append(f"Requirement missing from requirement-task-matrix.md: {req_id}")
    for unknown in sorted(traced_reqs - valid_reqs):
        errors.append(f"Unknown requirement reference in requirement-task-matrix.md: {unknown}")

    # 6. Tasks validation: unchecked (before Phase E/F), unknown/self deps, cycles, operational prereqs
    tasks_path = spec3 / "tasks.md"
    tasks_text = tasks_path.read_text(encoding="utf-8") if tasks_path.is_file() else ""
    checked_tasks = re.findall(r"^- \[[xX]\]\s+\*\*(T\d+\.\d+):", tasks_text, re.M)
    pending_tasks = re.findall(r"^- \[ \]\s+\*\*(T\d+\.\d+):", tasks_text, re.M)
    is_pre_impl = status_m is not None and "Phase D" in status_m.group(1)
    if is_pre_impl and checked_tasks:
        errors.append(f"Prematurely checked implementation tasks in tasks.md: {checked_tasks}")

    task_blocks = re.findall(r"^- \[[ xX]\]\s+\*\*(T\d+\.\d+):[^\n]+\*\*([\s\S]*?)(?=^- \[|^\#\# |\Z)", tasks_text, re.M)
    task_ids = [t[0] for t in task_blocks]
    if len(task_ids) != len(set(task_ids)):
        errors.append("Duplicate task IDs in tasks.md")
    task_id_set = set(task_ids)
    graph: dict[str, list[str]] = {}
    for tid, body in task_blocks:
        dep_m = re.search(r"\*\*Deps:\*\*\s*([^\n|]+)", body)
        deps = re.findall(r"T\d+\.\d+", dep_m.group(1)) if dep_m else []
        for d in deps:
            if d == tid:
                errors.append(f"Self-dependency detected on task {tid}")
            elif d not in task_id_set:
                errors.append(f"Task {tid} references unknown dependency {d}")
        for req_ref in re.findall(r"SPEC-003-(?:FR|NFR)-\d{3}", body):
            if req_ref not in valid_reqs:
                errors.append(f"Task {tid} references unknown requirement {req_ref}")
        graph[tid] = deps
    if _has_cycle(graph):
        errors.append("Circular task dependency detected in tasks.md")

    # Operational prerequisite: T06..T14 tasks must transitively depend on T05.1 or T05.2
    for tid in task_ids:
        major = int(tid[1:3])
        if 6 <= major <= 14:
            reach = _reachable(graph, tid)
            if "T05.1" not in reach and "T05.2" not in reach:
                errors.append(f"Operational prerequisite missing: {tid} does not depend on T05.1/T05.2")

    # 7. Decisions & premature verification claims
    dec_path = spec3 / "decisions.md"
    dec_text = dec_path.read_text(encoding="utf-8") if dec_path.is_file() else ""
    for pid in [f"PROP-003-{i:02d}" for i in range(1, 8)] + [f"OQ-003-{i:02d}" for i in range(1, 6)]:
        if pid not in dec_text:
            errors.append(f"Missing decision/open-question ID in decisions.md: {pid}")
    if "Product Owner Decision Ratification Complete" not in dec_text:
        errors.append("Missing Phase D ratification header in decisions.md")

    reg_text = (root / "docs/releases/SPECIFICATION_REGISTER.md").read_text(encoding="utf-8")
    if pending_tasks and re.search(
        r"^\|\s*`SPEC-003`\s*\|[^|\n]+\|[^|\n]+\|[^|\n]+\|[^|\n]+\|[^|\n]+\|[^|\n]+\|[^|\n]+\|[^|\n]+\|[^|\n]+\|\s*`?(?:Implemented|Merged|Released)`?(?:\s*\([^|\n]*\))?\s*\|",
        reg_text,
        re.M,
    ):
        errors.append("Premature SPEC-003 completion status in SPECIFICATION_REGISTER.md")

    ver_text = (spec3 / "verification.md").read_text(encoding="utf-8") if (spec3 / "verification.md").is_file() else ""
    if re.search(r"Runtime walking skeleton:\s*Passed", ver_text, re.I):
        errors.append("Premature application verification claim in verification.md")

    counts = {
        "spec003_md": len(md_files),
        "frs": len(frs),
        "nfrs": len(nfrs),
        "acs": len(acs),
        "tasks_total": len(task_ids),
        "tasks_completed": len(checked_tasks),
        "tasks_pending": len(pending_tasks),
        "spec002_md": s2_counts.get("md_files", 0),
    }
    return errors, counts


def main() -> int:
    errors, counts = validate_spec_003()
    print(f"SPEC-003 Markdown files: {counts['spec003_md']}")
    print(f"SPEC-003 FRs / NFRs / ACs: {counts['frs']} / {counts['nfrs']} / {counts['acs']}")
    print(
        "SPEC-003 implementation tasks "
        f"(total / completed / pending): {counts['tasks_total']} / {counts['tasks_completed']} / {counts['tasks_pending']}"
    )
    print(f"SPEC-002 preserved Markdown files: {counts['spec002_md']}")
    for err in errors:
        print(f"ERROR: {err}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
