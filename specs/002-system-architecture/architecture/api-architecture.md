# API & Contract Architecture

**Requirements:** `SPEC-002-AR-011` | **Contracts:** [`contracts/api-conventions.md`](../contracts/api-conventions.md), [`contracts/api-endpoint-inventory.md`](../contracts/api-endpoint-inventory.md)

- **Versioning & Naming:** All endpoints mount under `/api/v1/...` with plural noun resources (`/workspaces`, `/projects`, `/findings`, `/passports`). Breaking changes increment `/api/v2` with explicit deprecation headers (`Sunset`, `Deprecation`).
- **Standardized Envelopes:**
  - **Pagination & Filtering:** Cursor/limit-offset pagination (`items`, `next_cursor`, `total`) with typed query filters and `sort` allowlists.
  - **Error Envelope:** `{ "error": { "code", "message", "correlation_id", "details" } }` (zero stack traces or secrets).
  - **Idempotency & Rate Limits:** `Idempotency-Key` header for mutations/job triggers; Valkey sliding-window rate limits per IP/tenant.
  - **Async Jobs & Webhooks:** Long-running assessments return `202 Accepted` with `job_id` and status polling URL; outbound/inbound webhooks use HMAC-SHA256 signatures.
- **Generated TypeScript Clients:** `apps/api` exports OpenAPI 3.1 → `packages/api-client` (TypeScript + Zod schemas).
