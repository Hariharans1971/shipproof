# Dependency Scope Boundary (`SPEC-003` vs. Downstream Specs)

> **Rule:** Do not install downstream packages prematurely in `SPEC-003`. Keep lockfiles minimal, fast, and aligned with active requirements.

| Package / Service | `SPEC-003` (Monorepo) | Downstream Spec | Rationale for Inclusion or Deferral |
| :--- | :--- | :--- | :--- |
| `turbo`, `pnpm`, `next`, `react`, `typescript`, `tailwindcss`, `lucide-react`, `zod`, `eslint`, `prettier`, `vitest`, `@testing-library/react` | **Included** | — | Core JS/TS monorepo, Next.js walking skeleton, shared packages, lint/type/unit tests. |
| `fastapi`, `uvicorn[standard]`, `pydantic`, `pydantic-settings`, `httpx`, `structlog`, `pytest`, `pytest-asyncio`, `ruff`, `mypy`, `import-linter` | **Included** | — | Core Python workspace, FastAPI `/api/v1/health`, worker smoke, lint/type/unit tests. |
| `docker-compose.yml`, PostgreSQL, Valkey, SeaweedFS containers | **Excluded** | `SPEC-004` | Local container orchestration is `SPEC-004`. |
| GitHub Actions CI workflows, `pip-audit`, `pnpm audit`, license-check CI | **Excluded** | `SPEC-005` | Automated PR quality gates are `SPEC-005`. |
| `sqlalchemy`, `alembic`, `psycopg[binary]` | **Excluded** | `SPEC-006`, `SPEC-007` | Database & schema-per-tenant migrations begin in `SPEC-006`/`007`. |
| `@clerk/nextjs`, `@clerk/testing`, JWKS verifier | **Excluded** | `SPEC-008`, `SPEC-009` | Authentication & RBAC begin in `SPEC-008`/`009`. |
| `boto3` | **Excluded** | `SPEC-010` | Private S3 object storage begins in `SPEC-010`. |
| Full `shadcn/ui` catalog, `@xyflow/react`, `recharts`, `@tanstack/react-query`, `react-hook-form`, `playwright`, `axe-core` | **Excluded** | `SPEC-013`, `018`, `029`, `043` | Full design system, Trust Map, and E2E/a11y suites belong to downstream specs. |
| `celery`, `valkey` Python client, `opentelemetry-*` | **Excluded** | `SPEC-015`+ | Live Celery/Valkey queues and OTel instrumentation begin in `SPEC-015`. |
