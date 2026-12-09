# ShipProof — Specification Workflow

**Governing Constitution:** [`.specify/memory/constitution.md`](../../.specify/memory/constitution.md)  
**Canonical Framework:** `github/spec-kit` (`v1.4.9`, Antigravity `agy` integration) adapted for ShipProof  
**Last Updated:** 2026-12-09

---

## 1. Canonical Lifecycle & Antigravity Invocation

Every ShipProof change—from architecture to product features—follows the 12-step Specification-Driven Development (SDD) lifecycle:

`Research → Specify → Clarify → Plan → Tasks → Analyze → Approve → Implement → Verify → Review → Merge → Release`

In **Google Antigravity IDE**, official Spec Kit skills are discovered from `.agents/skills/speckit-*/SKILL.md` and invoked with hyphenated commands (`/speckit-constitution`, `/speckit-specify`, `/speckit-clarify`, `/speckit-plan`, `/speckit-tasks`, `/speckit-analyze`, `/speckit-checklist`, `/speckit-implement`).

> **Branch & ID Guardrail:** Do not allow Spec Kit helper scripts (`create_new_feature.py`) to auto-create conflicting branches or sequential feature numbers. Always use the exact `SPEC-XXX` ID and branch name from [`SPECIFICATION_REGISTER.md`](../releases/SPECIFICATION_REGISTER.md).

---

## 2. Distinct Approval Gates

| Gate | Owner | Required Before |
| :--- | :--- | :--- |
| **1. Requirements Approval** | Product / Human Reviewer | Moving a spec from `Draft` / `Clarification Required` to `Approved`. |
| **2. Architecture Approval** | Principal Architect / Human | Finalizing ADRs or system design (`SPEC-002`+). |
| **3. Implementation Authorization** | Human Lead | Starting code/infra tasks (`In Progress`). |
| **4. Verification Completion** | QA / Engineering | Transitioning from `Implemented` to `Verified` with actual command/test evidence. |
| **5. Merge Approval** | Human Reviewer | Merging a spec branch PR into `develop` or `main`. |
| **6. Deployment Approval** | Release Manager / Human | Deploying to staging/production or tagging a release. |

---

## 3. Mandatory Specification Contents & Stable IDs

Every specification directory `specs/<NNN>-<slug>/` must contain `spec.md`, `research.md`, `plan.md`, `tasks.md`, `decisions.md`, `acceptance-criteria.md`, and `verification.md`, covering:
- Unique specification ID (`SPEC-XXX`), title, business objective, scope, exclusions, user stories, functional requirements (`SPEC-XXX-FR-NNN`), non-functional requirements (`SPEC-XXX-NFR-NNN`), dependencies, risks, architecture decisions (`ADR-NNN`), security requirements, privacy requirements, acceptance criteria (`SPEC-XXX-AC-NNN`), implementation tasks (`SPEC-XXX-TASK-NNN`), test references (`SPEC-XXX-TEST-NNN`), verification evidence, target branch, target release, and current status.

---

## 4. Status Transitions

`Draft → Clarification Required → Approved → Planned → In Progress → Implemented → Verified → Reviewed → Merged → Released`

Exception states: `Blocked`, `Rejected`, `Superseded`. No work may be marked complete without recorded verification evidence.
