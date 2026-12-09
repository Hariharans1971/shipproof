---
name: specification-authoring
description: Author and structure ShipProof specifications under specs/ following the canonical SDD lifecycle and constitution.
---

# Specification Authoring

## 1. Purpose
Produce complete, unambiguous specifications (`spec.md`, `research.md`, `plan.md`, `tasks.md`, `decisions.md`, `acceptance-criteria.md`, `verification.md`) aligned with `.specify/memory/constitution.md`.

## 2. Inputs
- Target `SPEC-XXX` entry from `docs/releases/SPECIFICATION_REGISTER.md`
- Existing research, ADRs, and product docs

## 3. Prerequisites
- Active specification branch checked out; prior dependent specs approved.

## 4. Applicable Specifications
- `SPEC-000` through `SPEC-069`

## 5. Workflow
1. Read `.specify/memory/constitution.md` and `AGENTS.md`.
2. Inspect dependent specs and ADRs.
3. Populate `specs/<NNN>-<slug>/` using `.specify/templates/`.
4. Assign stable IDs (`SPEC-XXX-FR-NNN`, `NFR`, `AC`, `TASK`, `TEST`).
5. Submit for Requirements Approval before planning/implementation.

## 6. Restrictions
- Do not write application code during `Specify` or `Plan` phases.
- Do not fabricate GitHub issue/PR numbers or test results.

## 7. Expected Outputs
- Complete 7-file specification directory under `specs/<NNN>-<slug>/`.

## 8. Verification Requirements
- Validate all IDs, dependencies, internal links, and constitution alignment.

## 9. Failure Handling
- Set status to `Clarification Required` or `Blocked` and list open questions explicitly.
