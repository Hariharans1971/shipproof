# ShipProof — Test Strategy

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## 1. Testing Pyramid

| Layer | Tooling | Scope & Responsibility |
| :--- | :--- | :--- |
| **Static & Type Checks** | `ruff`, `mypy`, `tsc --noEmit`, ESLint, `pip-audit`, `pnpm audit` | Syntax, formatting, strict typing, circular imports, file-size ceiling (<1,000 lines), dependency CVEs. |
| **Backend Unit & Domain Tests** | `pytest`, `pytest-asyncio` | Domain services, RBAC `policies.py`, Pydantic schemas, AI gateway mocks, graph algorithms. |
| **Frontend Unit & Component Tests** | `vitest`, `@testing-library/react` | UI components, Zod form schemas, React Flow node rendering (with explicit container dimensions). |
| **Database & Tenant Isolation Tests** | `pytest` + ephemeral PostgreSQL | Alembic up/down migrations across `platform` + multiple `tenant_<id>` schemas; **cross-tenant isolation assertions**. |
| **API & Worker Integration Tests** | `pytest` + FastAPI `TestClient`/httpx + Celery eager/test worker | End-to-end API contracts, S3 upload/presigned URL lifecycle (SeaweedFS/RustFS), Celery job idempotency. |
| **End-to-End (E2E) Browser Tests** | `microsoft/playwright` + `@clerk/testing` | Critical user journeys (onboarding, Trust Map, Guided Manual QA, Passport export) using `setupClerkTestingToken()`. |

---

## 2. Mandatory Test Invariants

1. **Zero Unmocked External LLM Calls in CI:** Use deterministic mock/replay fixtures in CI so tests are fast, free, and reproducible.
2. **Cross-Tenant Isolation Gate:** Every PR touching database models, repositories, or auth policies must pass the cross-tenant isolation suite.
3. **Migration Round-Trip:** CI must verify `alembic upgrade head` on fresh `platform` and `tenant_<id>` schemas.
