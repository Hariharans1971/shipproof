# SPEC-002 Phase A: Backend Modular Monolith Evaluation (Domain C)

- **Provisional Stack:** Python `3.12+`, FastAPI (`v0.165.2`, `MIT`), Pydantic v2 (`MIT`), SQLAlchemy (`v2.1.10`, `MIT`), Alembic (`v1.20.1`, `MIT`), Psycopg 3 (`LGPL-3.0-only`, unmodified), `uv` (`Apache-2.0 OR MIT`), Uvicorn (`BSD-3-Clause`), HTTPX (`BSD-3-Clause`), Structlog (`MIT`/`Apache-2.0`).
- **Modular Domain Layout (`apps/api/src/domains/<domain>/`):**
  - Each domain strictly separates `router.py` (HTTP/versioned `/api/v1/...`), `schemas.py` (Pydantic contracts), `models.py` (SQLAlchemy ORM), `repository.py` (tenant-scoped DB queries), `service.py` (business logic), `policies.py` (deny-by-default RBAC), and `tests/`.
  - Enforce zero circular domain imports via `import-linter` / `ruff` (`SPEC-001-NFR-009`) and `≤ 999` lines/file (`SPEC-001-NFR-008`).
- **API Contracts, Transactions & Idempotency:**
  - Versioned `/api/v1` REST endpoints with deterministic OpenAPI 3.1 schema export to `packages/api-client` (TypeScript/Zod).
  - Explicit transaction boundaries per request; cursor/limit-offset pagination and typed query filters; standardized RFC 7807-style error payloads carrying `correlation_id` without stack traces.
  - Idempotency keys (`Idempotency-Key` header / webhook delivery ID) for mutations, billing, and async job triggers (`SPEC-001-NFR-002`).
- **Service Extraction Strategy:** Long-running scanners (`MOD-04`, `06`, `08`, `22`, `23`) already execute out-of-process in `apps/worker`; future independent scaling requires only swapping the queue adapter without rewriting domain logic.
