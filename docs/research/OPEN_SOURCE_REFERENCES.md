# ShipProof — Open-Source Engineering References

**Research Date:** 2026-12-09  
**Scope Note:** Based on publicly accessible official documentation, package registries, and repository metadata reviewed during Stage 01. We do not claim to have audited internal private source files that were not directly read.

---

## 1. Repository & Package Analysis (20 References)

| # | Repository | License | Reviewed Version / Status | Architecture & Modularity Insights | Testing & CI/CD Conventions | Commercial-Use Assessment |
| :- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `fastapi/full-stack-fastapi-template` | **MIT** | Current template (`uv` + SQLModel/SQLAlchemy + React/Vite/shadcn) | Clean `/backend` and `/frontend` separation; `pyproject.toml`, Alembic migrations, Docker Compose | Pytest (backend API/CRUD), Playwright (E2E), GitHub Actions | **Approved** — MIT, ideal reference for FastAPI + Alembic + Pytest layout |
| 2 | `vercel/turborepo` | **MIT** | Current (`turbo.json` pipeline) | `/apps` + `/packages` workspace layout; Go execution engine; content-aware task hashing | Jest/Vitest per package; Remote Caching in GitHub Actions | **Approved** — MIT, core monorepo orchestrator |
| 3 | `vercel/next.js` | **MIT** | Current App Router / Turbopack | Server Components (RSC) + Client Components + Edge/Node Middleware | Vitest/Jest + RTL for units; Playwright for full-stack E2E | **Approved** — MIT, primary frontend framework |
| 4 | `shadcn-ui/ui` | **MIT** | Current CLI copy-paste model | Radix UI primitives + Tailwind CSS copied into `components/ui/` | Vitest + React Testing Library (accessibility & behavior) | **Approved** — MIT, zero runtime lock-in |
| 5 | `sqlalchemy/sqlalchemy` | **MIT** | 2.0.x | Typed ORM (`Mapped`, `mapped_column`), async engine (`asyncpg`/`psycopg`), session lifecycle | Pytest suites; explicit transaction/session isolation | **Approved** — MIT, core ORM |
| 6 | `sqlalchemy/alembic` | **MIT** | 1.13+ | Versioned migration scripts (`env.py`), `version_table_schema` support for multi-tenancy | Migration up/down tests in Pytest | **Approved** — MIT, core schema migration tool |
| 7 | `clerk/javascript` | **MIT** (SDKs) / **Proprietary** (Cloud) | Current `@clerk/nextjs`, `@clerk/testing` | `<ClerkProvider>`, Next.js Middleware, JWT session tokens | `@clerk/testing` (`setupClerkTestingToken()`, `storageState`) | **Approved (with adapter)** — Isolate behind auth abstraction |
| 8 | `astral-sh/uv` | **Apache-2.0 OR MIT** | Current | Fast Rust-based Python package & workspace manager with `uv.lock` | Lockfile-pinned CI installs | **Approved** — Dual permissive license |
| 9 | `microsoft/playwright` | **Apache-2.0** | Current | Cross-browser E2E + `APIRequestContext`, auto-wait, Trace Viewer | Parallel workers, trace-on-failure in CI | **Approved** — Apache-2.0, core QA engine |
| 10 | `pytest-dev/pytest` | **MIT** | Current | Fixture-based DI, parametrized tests, plugin ecosystem | `pytest-asyncio`, coverage gates in CI | **Approved** — MIT, core Python test runner |
| 11 | `dequelabs/axe-core` | **MPL-2.0** | Current | Modular accessibility rule engine runnable inside Playwright | Automated WCAG 2.1/2.2 assertions | **Approved (with care)** — MPL-2.0 file-level copyleft; use as unmodified dependency |
| 12 | `GoogleChrome/lighthouse` | **Apache-2.0** | Current | Automated web performance, Core Web Vitals, accessibility, best practices | CLI/Node runner outputting JSON/HTML reports | **Approved** — Apache-2.0 |
| 13 | `OWASP/ASVS` | **CC BY-SA 4.0** | v4.0.3 / v5.0.0 | Structured security verification requirements (L1/L2/L3) | Checklist mapping to automated/manual controls | **Approved (attribution)** — CC BY-SA 4.0 for standard text; attribute OWASP |
| 14 | `ossf/scorecard` | **Apache-2.0** | Current | Automated open-source security health checks (branch protection, pinned deps, SAST) | CLI JSON output consumable by ShipProof | **Approved** — Apache-2.0 |
| 15 | `pypa/pip-audit` | **Apache-2.0** | Current | Audits Python environments/lockfiles against PyPI/OSV vulnerability DBs | CI dependency gate outputting JSON/SARIF | **Approved** — Apache-2.0 |
| 16 | `BerriAI/litellm` | **MIT** (core) / Commercial (Ent) | v1.100+ series | Unified SDK & proxy over 100+ LLM providers; OTel & Prometheus metrics | Unit/integration mocks; budget/rate-limit tests | **Approved (core)** — Avoid commercial enterprise proxy features |
| 17 | `langfuse/langfuse` | **MIT** (core OSS) | Current | Next.js + Worker + PostgreSQL + ClickHouse + Redis + S3; OTel native | Versioned SDK compatibility matrix | **Approved** — MIT reference for AI observability & OTel |
| 18 | `pydantic/pydantic-ai` | **MIT** | Current | Type-safe Python agent framework, provider-agnostic, native OTel | `pydantic-evals`, structured output validation | **Approved** — MIT, strong candidate for AI extraction/evals |
| 19 | `calcom/cal.com` | **AGPL-3.0** / Dual | Current | Large Next.js + Turborepo monorepo (`/apps`, `/packages`) | Vitest + Playwright + selective CI workspace filtering | **Reference Only (Do NOT copy)** — AGPL-3.0 is strong network copyleft |
| 20 | `xyflow/xyflow` | **MIT** (core) / Commercial (Pro) | Current (`@xyflow/react`) | Node-based graph canvas, custom nodes/edges, viewport virtualization | Explicit container dims in RTL; Playwright for drag/pointer | **Approved (core)** — MIT core for Trust Map & Assurance Graph |

---

## 2. Key Architectural Takeaways

1. **Monorepo Pattern:** Follow `vercel/turborepo` + `fastapi/full-stack-fastapi-template` (`/apps/web`, `/apps/api`, `/apps/worker`, `/packages/*`, `/infrastructure`, `/docs`).
2. **Copyleft Avoidance:** Never copy code from `calcom/cal.com` (AGPL-3.0). Keep `axe-core` (MPL-2.0) and `psycopg` (LGPL-3.0) as unmodified external dependencies.
3. **Observability & AI:** Follow `langfuse/langfuse` and `pydantic/pydantic-ai` patterns using OpenTelemetry + PostgreSQL + Redis + S3.
