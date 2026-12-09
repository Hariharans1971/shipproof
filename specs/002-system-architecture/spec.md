# SPEC-002: System Architecture — ShipProof

- **Specification ID:** `SPEC-002`
- **Title:** System Architecture (Architecture Research, Technology Selection & ADR Validation)
- **Target Branch:** `docs/002-system-architecture`
- **Target Release:** `v0.1.0` (unreleased)
- **Base Commit:** `7af7478` (`INC-001` closed on `develop`)
- **Current Status:** `Verified and Approved for Merge` (into `develop`; Product Owner Phase D Ratification `2026-12-09`; `v0.1.0` unreleased)
- **Governing Constitution:** [`.specify/memory/constitution.md`](../../.specify/memory/constitution.md) (`v1.0.0`, ratified `2026-12-09`)
- **Upstream Product Baseline:** [`SPEC-001`](../001-product-specification/spec.md) (`Merged` at `e9936ec`, PR #3)

---

## 1. Business Objective & Architectural Scope

Translate the approved `SPEC-001` product specification (`35` modules, `122` features, `122` FRs, `16` NFRs, `145` ACs, `35` business rules, `11` conceptual roles, `13` public + `22` app page categories) into a production-grade, multi-tenant SaaS system architecture without altering approved product requirements.

- **In Scope:** Official documentation and reference repository research, 15-domain technology evaluation, license & compatibility review, `25` architecture requirements (`SPEC-002-AR-001`–`025`), `20` architecture acceptance criteria (`SPEC-002-AC-001`–`020`), `28` architecture specifications (`23` Mermaid diagrams), `4` API/event contracts, `4` data-model specs, `4` traceability matrices, `4` checklists, `18` Phase C/C.1/D audit & baseline deliverables, and `scripts/verify_spec_002.py` (`ADR-001`–`005` ratified per `DEC-01`–`DEC-14` preserving conditional/deferred statuses).
- **Out of Scope:** Monorepo scaffolding (`SPEC-003`), Docker Compose (`SPEC-004`), CI/CD (`SPEC-005`), application code, dependency installation, database migrations, cloud provisioning, or ratifying ADRs.

## 2. Preserved Product & Governance Invariants

- All `70` registered specs (`SPEC-000`–`069`), `35` modules, `122` features/FRs, `16` NFRs, `145` ACs, `35` BRs, `17` personas, `11` roles, `13`+`22` page categories, `63` competitors, and `20`+`9` skills are preserved unchanged.
- All `5` architecture ADRs (`ADR-001`–`ADR-005`) reflect explicit Phase D Product Owner authorization (`2026-12-09`) with conditional and deferred decisions preserved in [`audit/phase-d-decision-docket.md`](./audit/phase-d-decision-docket.md).

## 3. Architecture Domain Traceability (`35` Modules & `16` NFRs)

| Architecture Domain | Primary Modules Covered | Primary NFRs | Downstream Specs | Phase A Research File |
| :--- | :--- | :--- | :--- | :--- |
| **A. Monorepo & Foundation** | Cross-cutting | `NFR-008`, `NFR-009` | `SPEC-003`–`005` | [`technology-comparison.md`](./research/technology-comparison.md) |
| **B. Frontend Architecture** | `MOD-01`–`35` UI, `MOD-05` Map | `NFR-005`, `NFR-013`, `NFR-014` | `SPEC-011`–`014`, `018` | [`frontend-evaluation.md`](./research/frontend-evaluation.md) |
| **C. Backend Modular Monolith** | `MOD-01`–`35` APIs | `NFR-001`, `NFR-009` | `SPEC-006`–`064` | [`backend-evaluation.md`](./research/backend-evaluation.md) |
| **D. PostgreSQL & Tenancy** | `MOD-02`, `MOD-34`, `MOD-35` | `NFR-004`, `NFR-006`, `NFR-012` | `SPEC-006`, `007`, `062` | [`tenancy-evaluation.md`](./research/tenancy-evaluation.md) |
| **E. Auth & Server RBAC** | `MOD-01`, `MOD-02`, `MOD-20`, `MOD-35` | `NFR-006`, `NFR-016` | `SPEC-008`, `009`, `059` | [`authentication-evaluation.md`](./research/authentication-evaluation.md) |
| **F. Background Jobs & Queue** | `MOD-04`, `06`–`10`, `16`, `24` | `NFR-002`, `NFR-004` | `SPEC-004`, `015`, `049` | [`worker-and-queue-evaluation.md`](./research/worker-and-queue-evaluation.md) |
| **G. Private Object Storage** | `MOD-08`, `09`, `11`, `19`, `21`, `29` | `NFR-007`, `NFR-011`, `NFR-012` | `SPEC-010`, `034`, `040` | [`storage-evaluation.md`](./research/storage-evaluation.md) |
| **H. AI Provider Gateway** | `MOD-11`, `14`, `26`, `27` | `NFR-007`, `NFR-015` | `SPEC-020`, `050`, `051` | [`ai-gateway-evaluation.md`](./research/ai-gateway-evaluation.md) |
| **I. Assurance Graph** | `MOD-05`, `12`, `16`–`19`, `29` | `NFR-001`, `NFR-011` | `SPEC-018`, `019`, `023` | [`assurance-graph-evaluation.md`](./research/assurance-graph-evaluation.md) |
| **J. Defensive Assurance** | `MOD-04`, `06`–`10`, `13`, `15`, `22`, `23` | `NFR-006`, `NFR-007` | `SPEC-026`–`033`, `043`–`048` | [`defensive-assurance-evaluation.md`](./research/defensive-assurance-evaluation.md) |
| **K. Testing & Quality Eng** | Cross-cutting + `MOD-08`–`10` | `NFR-005`, `NFR-006`, `NFR-008` | `SPEC-005`, `029`, `037` | [`testing-evaluation.md`](./research/testing-evaluation.md) |
| **L. Observability & Ops** | `MOD-24`, `32`, `34` | `NFR-003`, `NFR-010`, `NFR-016` | `SPEC-005`, `058`, `065` | [`observability-evaluation.md`](./research/observability-evaluation.md) |
| **M. Infrastructure & Deploy** | Cross-cutting + `MOD-35` | `NFR-003`, `NFR-004`, `NFR-012` | `SPEC-004`, `035`, `064`–`068` | [`infrastructure-evaluation.md`](./research/infrastructure-evaluation.md) |
| **N. Commercial Architecture** | `MOD-25`, `33` | `NFR-015`, `NFR-016` | `SPEC-056`, `057`, `060` | [`commercial-architecture-evaluation.md`](./research/commercial-architecture-evaluation.md) |
| **O. Privacy & Governance** | `MOD-26`, `28`, `29`, `34`, `35` | `NFR-007`, `NFR-016` | `SPEC-052`, `053`, `061`–`064` | [`privacy-and-data-governance.md`](./research/privacy-and-data-governance.md) |
