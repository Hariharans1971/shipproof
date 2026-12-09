---
name: architecture-review
description: Review system design, monorepo boundaries, ADRs, and domain modularity against ShipProof architectural standards.
---

# Architecture Review

## 1. Purpose
Validate system designs, monorepo boundaries, ADRs, and domain modularity against `.specify/memory/constitution.md`.

## 2. Inputs
- `docs/architecture/*`, `docs/adr/*`, active `SPEC-XXX` `plan.md` and `decisions.md`.

## 3. Prerequisites
- `.specify/memory/constitution.md` and `SPEC-002` context loaded.

## 4. Applicable Specifications
- `SPEC-002`, `SPEC-003`, `SPEC-006`–`SPEC-010`, `SPEC-019`

## 5. Workflow
1. Verify Turborepo/domain modularity and clean frontend/backend/worker boundaries.
2. Confirm no circular dependencies and ≤ 999-line ceiling.
3. Verify multi-tenant, S3 storage, and AI privacy invariants; record ADRs in `docs/adr/`.

## 6. Restrictions
- Do not finalize unvalidated stack choices outside `SPEC-002`+ without human approval.

## 7. Expected Outputs
- Architecture review findings and proposed/updated ADRs.

## 8. Verification Requirements
- Cross-check against constitution principles 3–18 and `verify_governance.py`.

## 9. Failure Handling
- Mark spec `Clarification Required` or `Blocked` on unresolved architectural conflicts.
