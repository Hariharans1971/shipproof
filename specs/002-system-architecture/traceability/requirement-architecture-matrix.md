# Requirement-to-Architecture Traceability Matrix (`SPEC-001` → `SPEC-002`)

Maps all `122` `SPEC-001` FRs (via their `35` module groups; see [`fr-individual-traceability.md`](./fr-individual-traceability.md) for 1:1 per-FR mapping of all `122` FRs) and all `16` `SPEC-001-NFR-001`–`016` to `SPEC-002-AR-*`, architecture specs, and `SPEC-002-AC-*`.

| SPEC-001 Requirement Group | Architecture Requirement(s) | Architecture Document(s) | SPEC-002 AC |
| :--- | :--- | :--- | :--- |
| `SPEC-001-FR-001`, `FR-036`–`038` (`MOD-01`) | `SPEC-002-AR-006`, `AR-007` | `authentication-architecture.md`, `authorization-architecture.md` | `SPEC-002-AC-007` |
| `SPEC-001-FR-002`, `FR-039`–`041` (`MOD-02`) | `SPEC-002-AR-005`, `AR-007`, `AR-019` | `multi-tenant-architecture.md`, `data-lifecycle.md` | `SPEC-002-AC-006` |
| `SPEC-001-FR-003`, `FR-042`–`044` (`MOD-03`) | `SPEC-002-AR-011`, `AR-020` | `api-architecture.md`, `assessment-architecture.md` | `SPEC-002-AC-008`, `013` |
| `SPEC-001-FR-004`–`010`, `FR-045`–`061` (`MOD-04`–`10`) | `SPEC-002-AR-010`, `AR-014`, `AR-020`, `AR-021` | `assurance-graph-architecture.md`, `assessment-architecture.md`, `worker-architecture.md` | `SPEC-002-AC-009`, `010`, `013` |
| `SPEC-001-FR-011`–`016`, `FR-062`–`077` (`MOD-11`–`16`) | `SPEC-002-AR-008`, `AR-018`, `AR-022` | `ai-gateway-architecture.md`, `findings-and-verification.md` | `SPEC-002-AC-009`, `011` |
| `SPEC-001-FR-017`–`021`, `FR-078`–`090` (`MOD-17`–`21`) | `SPEC-002-AR-009`, `AR-021`, `AR-022` | `release-and-evidence.md`, `client-acceptance-and-handover.md`, `object-storage-architecture.md` | `SPEC-002-AC-009`, `012` |
| `SPEC-001-FR-022`–`025`, `FR-091`–`099` (`MOD-22`–`25`) | `SPEC-002-AR-012`, `AR-013`, `AR-014`, `AR-017` | `frontend-architecture.md`, `observability-architecture.md`, `commercial-architecture.md` | `SPEC-002-AC-014`, `016`, `017` |
| `SPEC-001-FR-026`–`029`, `FR-100`–`108` (`MOD-26`–`29`) | `SPEC-002-AR-008`, `AR-018`, `AR-019` | `ai-gateway-architecture.md`, `privacy-architecture.md` | `SPEC-002-AC-011` |
| `SPEC-001-FR-030`–`035`, `FR-109`–`122` (`MOD-30`–`35`) | `SPEC-002-AR-005`, `AR-007`, `AR-011`, `AR-017`, `AR-023` | `api-architecture.md`, `commercial-architecture.md`, `authorization-architecture.md` | `SPEC-002-AC-006`, `007`, `008`, `017` |
| `SPEC-001-NFR-001`, `NFR-003`, `NFR-004`, `NFR-012` | `SPEC-002-AR-003`, `AR-004`, `AR-014`, `AR-015`, `AR-016` | `deployment-architecture.md`, `backup-and-recovery.md` | `SPEC-002-AC-013`, `015` |
| `SPEC-001-NFR-002`, `NFR-005`, `NFR-010`, `NFR-013`, `NFR-014` | `SPEC-002-AR-010`, `AR-012`, `AR-013` | `worker-architecture.md`, `frontend-architecture.md`, `observability-architecture.md` | `SPEC-002-AC-010`, `014`, `016` |
| `SPEC-001-NFR-006`, `NFR-007`, `NFR-011`, `NFR-015`, `NFR-016` | `SPEC-002-AR-005`–`009`, `AR-017`, `AR-020` | `multi-tenant-architecture.md`, `privacy-architecture.md`, `object-storage-architecture.md` | `SPEC-002-AC-006`, `007`, `011`, `012` |
| `SPEC-001-NFR-008`, `NFR-009` | `SPEC-002-AR-001`, `AR-002`, `AR-024`, `AR-025` | `monorepo-architecture.md`, `module-boundaries.md`, `ci-quality-architecture.md` | `SPEC-002-AC-003`, `004`, `020` |
