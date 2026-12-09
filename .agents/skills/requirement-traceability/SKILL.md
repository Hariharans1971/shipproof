---
name: requirement-traceability
description: Maintain end-to-end traceability across product modules, specifications, requirements, tasks, tests, branches, and releases.
---

# Requirement Traceability

## 1. Purpose
Ensure every requirement (`SPEC-XXX-FR/NFR`) maps to acceptance criteria, tasks, verification tests, and release milestones.

## 2. Inputs
- `docs/releases/SPECIFICATION_REGISTER.md`
- `docs/product/FEATURE_CATALOG.md`
- Active `specs/<NNN>-<slug>/` files

## 3. Prerequisites
- `docs/governance/REQUIREMENT_TRACEABILITY.md` read and understood.

## 4. Applicable Specifications
- `SPEC-000` through `SPEC-069`

## 5. Workflow
1. Verify each `FR`/`NFR` has at least one `AC`, `TASK`, and `TEST`.
2. Confirm all 35 product modules and 16 engineering deliverables remain mapped.
3. Update `SPECIFICATION_REGISTER.md` on scope or status changes.

## 6. Restrictions
- Never silently drop or combine product modules.
- Never invent requirement or test IDs.

## 7. Expected Outputs
- Verified traceability links across `SPECIFICATION_REGISTER.md` and `specs/`.

## 8. Verification Requirements
- Run `scripts/verify_governance.py` to confirm 70 spec IDs and 35 module mappings.

## 9. Failure Handling
- Flag orphan requirements or unmapped modules as `Blocked` until reconciled.
