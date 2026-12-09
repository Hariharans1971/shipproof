# SPEC-002 Phase A.1: Architecture Decision Inventory (`ADR-001`–`005` + Additional Decisions)

**All architecture decisions remain `Proposed` until explicit human ratification in `SPEC-002` Phase D.**

## 1. Existing ADRs (`docs/adr/`)

| ADR | Proposed Decision | Phase A.1 Status & Recommendation | Required Validation |
| :--- | :--- | :--- | :--- |
| **`ADR-001`** | Turborepo + pnpm + Next.js + FastAPI modular monolith + Celery (`uv`) | `Proposed` — **Validate & Keep** | Verify `turbo` + `uv` build/lint in `SPEC-003` |
| **`ADR-002`** | PostgreSQL `platform` + `tenant_<id>` schemas (+ `dedicated_db` Ent) | `Proposed` — **Validate Hybrid Model** | Run `benchmark-plan.md` in `SPEC-006`/`007`/`066` |
| **`ADR-003`** | Clerk Bearer JWT + independent server-side RBAC (`policies.py`) | `Proposed` — **Validate behind `AuthProvider`** | Verify JWKS rotation & guest MAU impact in `SPEC-008` |
| **`ADR-004`** | Provider-independent AI Gateway (fail-closed ZDR) | `Proposed` — **Simplify to internal `HTTPX` + Pydantic v2** | Verify fail-closed ZDR & OTel ledger in `SPEC-020` |
| **`ADR-005`** | Private S3-compatible object storage + PostgreSQL metadata ledger | `Proposed` — **SeaweedFS local; R2/S3 prod (MinIO excluded)** | Verify `boto3` presigned URLs & SHA-256 in `SPEC-004`/`010` |

## 2. Additional Architecture Decisions (Documented Without ADR Proliferation)

| Decision Area | Provisional Architectural Decision | Status | Target Spec |
| :--- | :--- | :--- | :--- |
| **Worker & Broker** | Celery 5.x + Valkey (`BSD-3-Clause`), at-least-once + idempotency keys, Linux Docker workers | `Proposed` | `SPEC-004`, `SPEC-015` |
| **Assurance Graph Persistence** | PostgreSQL relational tables + recursive CTEs (no separate graph DB in MVP/Pilot) | `Proposed` | `SPEC-019` |
| **Deployment Topology** | Vercel (`apps/web`) + Render/ECS (`apps/api`, isolated `apps/worker`) + Managed PG/Valkey + R2/S3 | `Proposed` | `SPEC-035`, `SPEC-068` |
| **API & Contract Strategy** | Versioned `/api/v1` FastAPI OpenAPI 3.1 → generated TypeScript/Zod client in `packages/api-client` | `Proposed` | `SPEC-003`, `SPEC-006` |
| **Observability** | OpenTelemetry (`1.46.1`+) + Structlog JSON + Sentry MIT SDKs, strict secret/PII redaction | `Proposed` | `SPEC-005`, `SPEC-015` |
| **Evidence Integrity** | Tamper-evident SHA-256 + Passport v2 signing + append-only audit logs (honoring TTL/deletion/legal hold) | `Proposed` | `SPEC-010`, `SPEC-034`, `SPEC-040` |
