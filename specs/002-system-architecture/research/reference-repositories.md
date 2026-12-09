# SPEC-002 Phase A: Reference Repositories Evaluation (`30` Repositories)

**Research Date:** `2026-12-09`
**Scope Note:** All 30 repositories below were inspected via official GitHub metadata, README/docs, and license records (never copied blindly; `calcom/cal.com` and `minio/minio` are explicitly non-copy/avoided).

| # | Repository | Verified License | Reviewed Version / Status | Key Architectural Pattern / Usage Restriction |
| :- | :--- | :--- | :--- | :--- |
| 1 | `github/spec-kit` | `MIT` | `v1.4.9` (local `agy`) | SDD workflow templates; never auto-create conflicting branches. |
| 2 | `vercel/turborepo` | `MIT` | Current (`turbo.json`) | Monorepo task graph & remote caching for `/apps` + `/packages`. |
| 3 | `nrwl/nx` | `MIT` (core) | Current | Evaluated alternative; heavier than Turborepo, Powerpack/Cloud are commercial. |
| 4 | `vercel/next.js` | `MIT` | `v16.5.0` | App Router RSC + Client Components + Edge/Node Middleware. |
| 5 | `facebook/react` | `MIT` | React 19.x | UI runtime powering Next.js, `@xyflow/react`, and `shadcn/ui`. |
| 6 | `shadcn-ui/ui` | `MIT` | CLI copy-paste | Radix + Tailwind primitives owned in repo; zero runtime lock-in. |
| 7 | `fastapi/fastapi` | `MIT` | `v0.165.2` | Async modular monolith API + OpenAPI 3.1 schema generation. |
| 8 | `fastapi/full-stack-fastapi-template` | `MIT` | Current `uv` template | Reference layout for `pyproject.toml`, Alembic, Pytest, Docker Compose. |
| 9 | `sqlalchemy/sqlalchemy` | `MIT` | `v2.1.10` | `AsyncEngine`, `Mapped` models, transaction-scoped `SET LOCAL search_path`. |
| 10 | `sqlalchemy/alembic` | `MIT` | `v1.20.1` | Dual `platform` / `tenant` migration trees via `version_table_schema`. |
| 11 | `pydantic/pydantic` | `MIT` | v2.x | Request/response validation, AI structured output schemas, settings. |
| 12 | `astral-sh/uv` | `Apache-2.0 OR MIT` | Current | Deterministic `uv.lock` Python dependency & workspace management. |
| 13 | `clerk/javascript` | `MIT` (SDKs) / Prop. Cloud | `@clerk/nextjs`, `@clerk/testing` | Auth UI/JWTs; must sit behind backend `AuthProvider` + `policies.py`. |
| 14 | `celery/celery` | `BSD-3-Clause` | 5.x | Async worker tasks, retries, Beat schedules; run in Linux Docker on Windows. |
| 15 | `valkey-io/valkey` | `BSD-3-Clause` | Active | Preferred Redis-compatible broker/cache without SSPL/AGPL. |
| 16 | `redis/redis` | `RSALv2/SSPLv1/AGPLv3` | 7.4+ / 8.0+ | Evaluated alternative; avoided for self-hosted due to licensing. |
| 17 | `minio/minio` | `AGPLv3` | **Archived (2026)** | **Do not adopt**; archived upstream. Use SeaweedFS/RustFS (`Apache-2.0`). |
| 18 | `microsoft/playwright` | `Apache-2.0` | Active | E2E tests + sandboxed functional QA engine (`MOD-08`) with trace capture. |
| 19 | `pytest-dev/pytest` | `MIT` | Active | Backend unit, integration, RBAC, migration, and isolation test runner. |
| 20 | `vitest-dev/vitest` | `MIT` | Active | Fast ESM frontend unit/component test runner. |
| 21 | `dequelabs/axe-core` | `MPL-2.0` | Active | Accessibility rule engine (`MOD-22`); keep as unmodified npm dependency. |
| 22 | `GoogleChrome/lighthouse` | `Apache-2.0` | Active | Core Web Vitals & performance auditing (`MOD-23`). |
| 23 | `xyflow/xyflow` | `MIT` (core) | `@xyflow/react` | Interactive Trust Map & Assurance Graph UI (`MOD-05`). |
| 24 | `BerriAI/litellm` | `MIT` (core) | Active | Multi-provider LLM routing candidate; avoid commercial enterprise features. |
| 25 | `langfuse/langfuse` | `MIT` (core) / `ee/` Comm. | v3+ | Reference for OTel LLM tracing, Postgres+ClickHouse+S3 architecture. |
| 26 | `pydantic/pydantic-ai` | `MIT` | Active | Type-safe structured AI extraction & `pydantic-evals` candidate (`MOD-11`, `27`). |
| 27 | `open-telemetry/opentelemetry-python` | `Apache-2.0` | `v1.46.x` | Distributed tracing across FastAPI, Celery, SQLAlchemy, and AI Gateway. |
| 28 | `getsentry/sentry` | `BSL/FSL` (srv) / `MIT` (SDK) | Active | Error/APM telemetry via MIT SDKs only. |
| 29 | `OWASP/ASVS` | `CC BY-SA 4.0` | `v5.0.0` / `v4.0.3` | Defensive security baseline controls (`MOD-06`, `MOD-29`); attribute OWASP. |
| 30 | `ossf/scorecard` | `Apache-2.0` | Active | Supply-chain posture checks (`MOD-06`) consumable as JSON/SARIF. |
