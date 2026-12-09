# ShipProof — Requirement Traceability Standard

**Governing Constitution:** [`.specify/memory/constitution.md`](../../.specify/memory/constitution.md)  
**Specification Register:** [`SPECIFICATION_REGISTER.md`](../releases/SPECIFICATION_REGISTER.md)  
**Last Updated:** 2026-12-09

---

## 1. Global Identifier Grammar

Every artifact in ShipProof is globally traceable using its Specification ID prefix:

| Artifact Type | Format | Example |
| :--- | :--- | :--- |
| **Specification** | `SPEC-NNN` | `SPEC-007` |
| **Functional Requirement** | `SPEC-NNN-FR-NNN` | `SPEC-007-FR-001` |
| **Non-Functional Requirement** | `SPEC-NNN-NFR-NNN` | `SPEC-007-NFR-001` |
| **Acceptance Criterion** | `SPEC-NNN-AC-NNN` | `SPEC-007-AC-001` |
| **Implementation Task** | `SPEC-NNN-TASK-NNN` | `SPEC-007-TASK-001` |
| **Verification Test** | `SPEC-NNN-TEST-NNN` | `SPEC-007-TEST-001` |
| **Architecture Decision** | `ADR-NNN` | `ADR-002` |

---

## 2. End-to-End Traceability Chain

`Product Module (1–35)` → `SPEC-NNN` → `SPEC-NNN-FR/NFR` → `SPEC-NNN-AC` → `SPEC-NNN-TASK` → `SPEC-NNN-TEST` → `Git Branch & PR` → `Release Version`

No requirement may be marked `Verified` without at least one mapped `AC`, `TASK`, and `TEST` with recorded execution evidence.
