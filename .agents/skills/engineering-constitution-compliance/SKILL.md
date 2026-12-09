---
name: engineering-constitution-compliance
description: Audit code, documentation, and PRs against all 28 principles of the ShipProof Engineering Constitution.
---

# Engineering Constitution Compliance

## 1. Purpose
Verify that all deliverables comply with `.specify/memory/constitution.md` and `AGENTS.md`.

## 2. Inputs
- Changed files, active `SPEC-XXX`, `.specify/memory/constitution.md`.

## 3. Prerequisites
- `.specify/memory/constitution.md` ratified.

## 4. Applicable Specifications
- `SPEC-000` through `SPEC-069`

## 5. Workflow
1. Check spec-first authorization and branch naming.
2. Verify ≤ 999-line ceiling, modularity, and no circular dependencies.
3. Verify tenant isolation, backend RBAC, private S3, AI ZDR, and defensive-only rules.
4. Confirm quality gates and honest test reporting.

## 6. Restrictions
- Never waive security, tenancy, or defensive-only invariants.

## 7. Expected Outputs
- Constitution compliance checklist with pass/fail per principle.

## 8. Verification Requirements
- Automated checks (`verify_governance.py`, `ruff`, `mypy`, `pytest`) + human review.

## 9. Failure Handling
- Block PR approval and report exact violated constitution principle(s).
