# Architecture Consistency Audit (`AUD-003`, Frontend, Backend, Contracts)

- **Monorepo (`AUD-003`):** Reconciled on `apps/api/src/domains/` (`main.py`, `alembic/versions/{platform,tenant}/`, `apps/worker/src/`, `packages/api-client/`).
- **Frontend (`13` Public + `22` App Categories):** Verified route groups, `6` UI states, `@xyflow/react` + keyboard table fallback, externalized i18n, and backend RBAC supremacy (`SPEC-001-NFR-005` runtime `axe-core` deferred).
- **Backend (`35` Modules):** Verified `router → service → repository → models`, zero circular dependency rule (`import-linter` deferred to `SPEC-005`), and separated proposer (`MOD-14`/`15`) vs. validator (`MOD-16`).
- **API & Event Contracts:** Verified `/api/v1`, error envelope, `correlation_id`, `Idempotency-Key`, Valkey rate limits, HMAC webhooks, and 35-module endpoint coverage.
