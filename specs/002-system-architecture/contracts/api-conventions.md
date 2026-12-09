# API Conventions & Contract Standards (`/api/v1`)

**Requirements:** `SPEC-002-AR-011`

- **Base Path & Versioning:** `/api/v1/...` (REST + JSON, UTF-8, ISO-8601 UTC timestamps `SPEC-001-NFR-014`). Deprecation uses `Deprecation` & `Sunset` headers with minimum 90-day migration window before `/api/v2`.
- **Authentication & Tenancy:** `Authorization: Bearer <JWT>` verified via JWKS (`401` on failure). Tenant-scoped routes use `/api/v1/workspaces/{workspace_slug}/...` and resolve `TenantContext` server-side (`403` on non-member).
- **Pagination, Filtering & Sorting:** `GET` lists accept `cursor`, `limit` (default `25`, max `100`), allowlisted `sort` (`-created_at`), and typed filters; return `{ "items": [...], "next_cursor": "...", "total": 123 }`.
- **Idempotency & Rate Limits:** Mutations and `202 Accepted` async job triggers support `Idempotency-Key` (`24h` replay window). Valkey enforces per-IP and per-tenant rate limits (`429 Retry-After`).
- **Representative Core Contracts:**
  - `POST /api/v1/workspaces/{slug}/projects/{id}/assessments` → `202 Accepted` `{ "job_id", "status": "queued", "poll_url", "correlation_id" }`
  - `GET /api/v1/workspaces/{slug}/projects/{id}/readiness` → `200 OK` `{ "verdict": "Ready|Ready with approved exceptions|Not ready|Insufficient evidence", "blockers": [...], "evaluated_at" }`
- **Client Generation:** `apps/api` exports OpenAPI 3.1 → `packages/api-client` (TypeScript + Zod).
