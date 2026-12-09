---
name: change-request-management
description: Manage formal scope, architecture, and constitution change requests after specification approval.
---

# Change Request Management

## 1. Purpose
Control post-approval changes to requirements, architecture decisions, or the Engineering Constitution without scope drift.

## 2. Inputs
- Proposed change rationale, affected `SPEC-XXX` IDs, and downstream dependencies.

## 3. Prerequisites
- `docs/governance/CHANGE_MANAGEMENT.md` reviewed.

## 4. Applicable Specifications
- `SPEC-000` through `SPEC-069`

## 5. Workflow
1. Document impacted `FR`, `NFR`, `AC`, `TASK`, and downstream specs.
2. Record decision/trade-offs in `decisions.md` or a new `ADR-NNN`.
3. Request explicit human approval.
4. Update `SPECIFICATION_REGISTER.md`, `CHANGELOG.md`, and `PROJECT_STATUS.md`.

## 6. Restrictions
- Never modify approved scope or constitution principles without human approval.

## 7. Expected Outputs
- Approved change record and updated traceability artifacts.

## 8. Verification Requirements
- Re-run consistency analysis after applying approved changes.

## 9. Failure Handling
- Reject or defer unapproved scope changes and keep status `Clarification Required`.
