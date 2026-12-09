# SPEC-002: Architecture Acceptance Criteria (`SPEC-002-AC-001` – `020`)

| AC ID | Area | Requirement Refs | Verification Method | Expected Evidence | Status | Responsible Spec |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SPEC-002-AC-001` | **System Architecture Completeness** | `SPEC-002-AR-001`, `002` | `verify_spec_002.py` + review | All `28` `architecture/*.md` specs & `21` Mermaid diagrams present | `Verified (Doc)` | `SPEC-002` |
| `SPEC-002-AC-002` | **Product Requirement Coverage** | `SPEC-002-AR-001`–`025` | `verify_spec_002.py` | `100%` of `35` modules, `122` FRs, `16` NFRs mapped | `Verified (Doc)` | `SPEC-002` |
| `SPEC-002-AC-003` | **Module Ownership & Boundaries** | `SPEC-002-AR-001`, `002` | `import-linter` / `ruff` | `35` backend domain boundaries defined; `0` circular imports | `Deferred (Runtime)` | `SPEC-003`, `SPEC-005` |
| `SPEC-002-AC-004` | **Dependency Direction & File Ceiling** | `SPEC-002-AR-001`, `002` | `verify_governance.py` / CI | `router → service → repository`; all manual files `<= 999` lines | `Verified (Doc)` / `Deferred (Code)` | `SPEC-003`, `SPEC-005` |
| `SPEC-002-AC-005` | **Data Ownership & Logical Model** | `SPEC-002-AR-005`, `009` | `verify_spec_002.py` + Alembic | Complete entity inventory, data dictionary, and ER diagrams | `Verified (Doc)` / `Deferred (DB)` | `SPEC-006` |
| `SPEC-002-AC-006` | **Tenant Isolation Design** | `SPEC-002-AR-005` | `pytest` isolation suite | `SET LOCAL search_path`, `shipproof_app` role, Tenant A vs B = `0` leaks | `Deferred (Runtime)` | `SPEC-007` |
| `SPEC-002-AC-007` | **Authentication & Server RBAC** | `SPEC-002-AR-006`, `007` | `pytest` RBAC + `@clerk/testing` | JWKS verification + 11-role `policies.py` deny-by-default | `Deferred (Runtime)` | `SPEC-008`, `SPEC-009` |
| `SPEC-002-AC-008` | **API Contracts & OpenAPI** | `SPEC-002-AR-011` | OpenAPI schema diff + `Vitest` | Versioned `/api/v1`, error envelope, generated TS/Zod client | `Deferred (Runtime)` | `SPEC-003`, `SPEC-006` |
| `SPEC-002-AC-009` | **Evidence Lifecycle & Assurance Graph** | `SPEC-002-AR-009`, `019` | `pytest` graph & stale tests | Relational CTE graph, `Stale` propagation (`BR-007`), tamper-evident IDs | `Deferred (Runtime)` | `SPEC-019`, `SPEC-034` |
| `SPEC-002-AC-010` | **Worker & Queue Lifecycle** | `SPEC-002-AR-010` | `pytest` Celery/Valkey tests | At-least-once + idempotency keys, DLQ, Linux Docker workers | `Deferred (Runtime)` | `SPEC-004`, `SPEC-015` |
| `SPEC-002-AC-011` | **AI Privacy & Fail-Closed ZDR** | `SPEC-002-AR-008`, `018` | `pytest` mocked AI gateway | Fail-closed on unverified ZDR, secret redaction, token ledger | `Deferred (Runtime)` | `SPEC-020`, `SPEC-050` |
| `SPEC-002-AC-012` | **Private Object Storage Authz** | `SPEC-002-AR-009`, `019` | `pytest` SeaweedFS/R2 tests | Private buckets, 2-phase upload, SHA-256, short-lived presigned URLs | `Deferred (Runtime)` | `SPEC-004`, `SPEC-010` |
| `SPEC-002-AC-013` | **Deployment Topology & Isolation** | `SPEC-002-AR-015` | Staging deploy + SSRF checks | 5 environment profiles, SSRF egress blocks on worker sandboxes | `Deferred (Infra)` | `SPEC-004`, `SPEC-035`, `068` |
| `SPEC-002-AC-014` | **Observability & Redaction** | `SPEC-002-AR-013` | OTel span + log tests | `correlation_id` propagation Web → API → Worker, 0 secret logs | `Deferred (Runtime)` | `SPEC-005`, `SPEC-015` |
| `SPEC-002-AC-015` | **Backup & Disaster Recovery** | `SPEC-002-AR-016` | `SPEC-065` restore drill | PITR/WAL + `pg_dump -n` restore drill + object storage recovery | `Deferred (Infra)` | `SPEC-065` |
| `SPEC-002-AC-016` | **Test & Accessibility Strategy** | `SPEC-002-AR-012`, `014` | CI dry-run + `axe-core` | Unit, integration, isolation, RBAC, E2E, `axe-core` AA gates | `Deferred (CI)` | `SPEC-005`, `SPEC-043` |
| `SPEC-002-AC-017` | **Operational Risk & Cost Governance** | `SPEC-002-AR-017`, `020` | Risk & benchmark review | `ARCH-RISK-001`–`007` tracked; `benchmark-plan.md` scheduled | `Verified (Doc)` | `SPEC-002`, `SPEC-007`, `066` |
| `SPEC-002-AC-018` | **Downstream Specification Mapping** | `SPEC-002-AR-001`–`025` | `verify_spec_002.py` | Every `SPEC-003`–`SPEC-069` mapped to valid branches & prerequisites | `Verified (Doc)` | `SPEC-002` |
| `SPEC-002-AC-019` | **ADR Consistency & Ratification Lifecycle** | `SPEC-002-AR-001`–`025` | `verify_spec_002.py` | `ADR-001`–`005` & `DEC-01`–`14` reflect human-authorized `Accepted`/`Conditional`/`Provisional`/`Deferred` statuses with approval evidence | `Verified (Doc)` | `SPEC-002` |
| `SPEC-002-AC-020` | **Governance & Invariant Preservation** | `SPEC-002-AR-001`–`025` | `verify_governance.py` + `verify_spec_001.py` | `70` specs, `35` modules, `122` FRs, `145` ACs, `0` errors | `Verified (Doc)` | `SPEC-002` |
