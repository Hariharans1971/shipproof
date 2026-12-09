# SPEC-002 Phase A.1: 21-Component Dependency Compatibility Matrix

**Research Date:** `2026-12-09`
**Important:** All entries below reflect **Researched Compatibility** only. **Experimentally Verified Compatibility** is **`Not Yet Tested`** until `SPEC-003` (monorepo scaffold), `SPEC-004` (Docker services), and `SPEC-005` (CI gates) execute lockfile resolution and integration smoke tests.

| # | Component | Target Series / Version | Runtime Requirements | Researched Compatibility Constraints | Experimental Status | Validation Spec |
| :- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Node.js** | `22 LTS`+ | Windows/Linux x64/ARM64 | Required by Next.js `16.5.x`, Vitest `5.1.2`, Playwright | `Not Yet Tested` | `SPEC-003`, `SPEC-005` |
| 2 | **pnpm** | `9.x` / `10.x` | Node `22 LTS`+ | Workspace protocol (`workspace:*`), strict lockfile | `Not Yet Tested` | `SPEC-003`, `SPEC-005` |
| 3 | **Turborepo** | `v2.x` | Node `22 LTS`+, `pnpm` | Orchestrates JS/TS + wrapped Python `uv` tasks | `Not Yet Tested` | `SPEC-003`, `SPEC-005` |
| 4 | **Next.js** | `16.5.x` (`16.5.1`) | Node `22 LTS`+, React `19.3.1` | App Router RSC; requires React 19 compatibility for UI libs | `Not Yet Tested` | `SPEC-003`, `SPEC-013` |
| 5 | **React** | `19.3.1` | Browser / Node SSR | Compatible with `@xyflow/react 13.x`, `shadcn/ui`, `Vitest 5.x` | `Not Yet Tested` | `SPEC-003`, `SPEC-013` |
| 6 | **TypeScript** | `5.x` | Node `22 LTS`+ | `strict: true`; consumes OpenAPI-generated types | `Not Yet Tested` | `SPEC-003`, `SPEC-005` |
| 7 | **Tailwind CSS** | `4.x` / `3.4+` | PostCSS / Next.js | Verify `shadcn/ui` CLI template alignment in `SPEC-003`/`013` | `Not Yet Tested` | `SPEC-003`, `SPEC-013` |
| 8 | **Python** | `3.12+` / `3.13+` | Windows (`3.12.13` local) & Linux | Required by FastAPI `0.166.0`, SQLAlchemy `2.1.9`, Pydantic v2 | `Not Yet Tested` (`3.12.13` CLI ok) | `SPEC-003`, `SPEC-004` |
| 9 | **uv** | Latest stable | Windows & Linux | Deterministic `uv.lock`; `.venv` isolation | `Not Yet Tested` | `SPEC-003`, `SPEC-005` |
| 10 | **FastAPI** | `0.166.0` (or `0.165.2`) | Python `3.12+`, Pydantic v2 | Native ASGI (`Uvicorn`); exports OpenAPI 3.1 | `Not Yet Tested` | `SPEC-003`, `SPEC-005` |
| 11 | **Pydantic** | `v2.x` | Python `3.12+` | Shared by FastAPI & AI Gateway structured outputs | `Not Yet Tested` | `SPEC-003`, `SPEC-006` |
| 12 | **SQLAlchemy** | `2.1.9` (or `2.0.58`) | Python `3.12+`, `psycopg 3` | AsyncEngine + `SET LOCAL search_path` | `Not Yet Tested` | `SPEC-004`, `SPEC-006`, `SPEC-007` |
| 13 | **Alembic** | `1.20.1` | SQLAlchemy `2.x` | Dual `platform` / `tenant_<id>` `version_table_schema` | `Not Yet Tested` | `SPEC-006`, `SPEC-007` |
| 14 | **Psycopg** | `3.x` (`psycopg[binary]`) | PostgreSQL `16+` | `LGPL-3.0-only` unmodified dep; async driver | `Not Yet Tested` | `SPEC-004`, `SPEC-006` |
| 15 | **Celery** | `5.x` | Python `3.12+`, Valkey | Windows `prefork` unsupported → run in Linux Docker (`SPEC-004`) | `Not Yet Tested` | `SPEC-004`, `SPEC-015` |
| 16 | **Valkey** | `8.x` | Linux Docker | Wire-compatible with Redis 7.2 (`kombu`/`redis-py`) | `Not Yet Tested` | `SPEC-004`, `SPEC-015` |
| 17 | **PostgreSQL** | `16+` | Linux Docker / Managed | `SET LOCAL search_path`, PITR/WAL | `Not Yet Tested` | `SPEC-004`, `SPEC-006`, `SPEC-007` |
| 18 | **Object Storage SDK** | `boto3` (latest) | Python `3.12+`, S3-compat | S3 v4 signatures vs. SeaweedFS/RustFS Docker host headers | `Not Yet Tested` | `SPEC-004`, `SPEC-010` |
| 19 | **Playwright** | Latest stable | Node `22+` / Python + Docker | `mcr.microsoft.com/playwright` Linux sandbox + SSRF egress block | `Not Yet Tested` | `SPEC-005`, `SPEC-029` |
| 20 | **Vitest** | `5.1.2` | Node `22+`, Vite/React | RTL unit tests (explicit container dims for `@xyflow/react`) | `Not Yet Tested` | `SPEC-003`, `SPEC-005` |
| 21 | **Pytest** | Latest stable | Python `3.12+` | `pytest-asyncio`, disposable PostgreSQL isolation & RBAC suites | `Not Yet Tested` | `SPEC-003`, `SPEC-005`, `SPEC-007` |
