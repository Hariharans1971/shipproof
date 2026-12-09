---
name: specification-consistency-analysis
description: Analyze specifications, roadmaps, ADRs, and governance docs for contradictions, circular dependencies, or missing criteria.
---

# Specification Consistency Analysis

## 1. Purpose
Detect contradictions, duplicate requirements, circular dependencies, stale statuses, and broken links across ShipProof specs and docs.

## 2. Inputs
- `docs/releases/SPECIFICATION_REGISTER.md`, `specs/`, `docs/adr/`, `PROJECT_STATUS.md`

## 3. Prerequisites
- Target specification or roadmap updated.

## 4. Applicable Specifications
- `SPEC-000` through `SPEC-069`

## 5. Workflow
1. Check specification IDs and branch names for uniqueness.
2. Validate dependency graph is acyclic (DAG).
3. Cross-check `PROJECT_STATUS.md`, `VERSION_ROADMAP.md`, and `BRANCH_PLAN.md`.
4. Verify internal Markdown links and file-length limits (≤ 999 lines).

## 6. Restrictions
- Do not auto-advance specification status without evidence.

## 7. Expected Outputs
- Consistency report listing pass/fail items and exact file paths.

## 8. Verification Requirements
- Execute `scripts/verify_governance.py` and record exit code and output.

## 9. Failure Handling
- Block merge until all dependency cycles, broken links, or conflicts are resolved.
