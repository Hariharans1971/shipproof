# ShipProof — Technology Stack Comparison & Selection

**Research Date:** 2026-12-09  
**Status:** **Proposed** (Pending validation and finalization in `SPEC-002: System Architecture`)

---

## 1. Stack Evaluation Summary (Proposed Candidates)

| Layer | Selected Stack | Alternatives Evaluated | Rationale |
| :--- | :--- | :--- | :--- |
| **Monorepo** | **Turborepo + pnpm workspaces** | Nx, Bazel, separate repos | Lightweight, MIT-licensed, content-aware caching, clean `/apps` + `/packages` boundaries. |
| **Frontend** | **Next.js (App Router), React, TypeScript, Tailwind CSS, shadcn/ui, Lucide, TanStack Query, Zod, React Hook Form, React Flow, Recharts** | Remix, Vue/Nuxt, Vite SPA, Cytoscape.js | RSC + SSR performance, type-safe validation (Zod), full code ownership with shadcn/ui (MIT), best-in-class graph UX with `@xyflow/react` (MIT). |
| **Frontend Testing** | **Vitest + React Testing Library + Playwright** | Jest, Cypress | Vitest is fast and ESM-native; Playwright handles both E2E and ShipProof's own QA engine. |
| **Backend API** | **Python 3.12+, FastAPI, Pydantic v2, SQLAlchemy 2.0, Alembic, Psycopg 3** | Django/DRF, Node/NestJS, Go | Async performance, native OpenAPI + Pydantic validation, best ecosystem for AI/security tooling. |
| **Python Tooling** | **uv, Ruff, mypy, Pytest** | Poetry, Flake8/Black, Pyright | `uv` is orders of magnitude faster with deterministic `uv.lock`; Ruff unifies lint + format. |
| **Async Workers** | **Celery + Valkey (or Redis)** | Temporal, ARQ, Dramatiq | Mature, battle-tested task routing, retries, and Python ecosystem compatibility. Valkey preferred over Redis 7.4+ for BSD-3-Clause licensing. |
| **Database** | **PostgreSQL 16+ (candidate: shared `platform` + `tenant_<id>` schemas)** | Shared tables + RLS, DB-per-tenant | Strong logical isolation, clean per-tenant export/deletion, manageable ops cost for early SaaS. See [MULTI_TENANT_DESIGN.md](../architecture/MULTI_TENANT_DESIGN.md). |
| **Object Storage** | **Private S3-compatible (AWS S3 / Cloudflare R2 prod; SeaweedFS or RustFS local/self-hosted)** | PostgreSQL BYTEA, MinIO (archived) | Scalable for screenshots, Playwright traces, PDFs, and evidence bundles with presigned URLs. |
| **Auth** | **Clerk (Bearer JWT) + Independent Server-Side RBAC** | Auth0, Keycloak, custom JWT | Rapid secure auth (MFA, passkeys, orgs) while keeping authorization strictly in ShipProof's backend. |
| **AI Abstraction** | **Internal Provider-Independent Gateway (LiteLLM / Pydantic AI)** | Hardcoded OpenAI SDK, LangChain | Prevents vendor lock-in, supports ZDR routing, per-tenant budgets, and local models. |
| **Observability** | **OpenTelemetry, structured JSON logs, error monitoring, AI usage ledger** | Custom logging only | End-to-end trace correlation from Next.js → FastAPI → Celery → LLM calls. |

---

## 2. Redis vs. Valkey Comparison

| Criterion | Valkey | Redis (7.4–7.8) | Redis (8.0+) |
| :--- | :--- | :--- | :--- |
| **License** | **BSD-3-Clause** (OSI-approved, Linux Foundation) | **RSALv2 / SSPLv1** (Source-available, non-OSI) | **Tri-license:** RSALv2, SSPLv1, or **AGPLv3** (OSI-approved only under AGPLv3) |
| **Compatibility** | Wire-compatible with Redis 7.2.x (`redis-py` / Celery work unmodified) | Wire-compatible; newer RDB formats may diverge | Adds built-in JSON/vector/time-series modules |
| **Operational Fit** | **Recommended default** for self-hosted/Docker and avoiding AGPLv3/SSPLv1 friction | Avoid for self-hosted SaaS due to source-available restrictions | Acceptable if using managed cloud service or if legal approves AGPLv3 |

---

## 3. Object Storage Alternatives Comparison

| Engine | License | Maintenance Status (2026) | Operational Notes |
| :--- | :--- | :--- | :--- |
| **AWS S3** | Proprietary Managed | GA / Industry Standard | Zero maintenance, highest ecosystem compatibility, egress fees apply. |
| **Cloudflare R2** | Proprietary Managed | GA / Production-Ready | S3-compatible API, zero egress fees, ideal for high-artifact download volume. |
| **SeaweedFS** | **Apache-2.0** | Active & Production-Ready | Mature Go distributed store with S3 API; strong small-file performance. |
| **RustFS** | **Apache-2.0** | Active (1.0 GA in 2026) | High-performance Rust S3-compatible drop-in replacement for local/self-hosted use. |
| **Garage** | **AGPLv3** | Stable / Production-Ready | Rust geo-distributed S3 store; AGPLv3 copyleft applies. |
| **MinIO (Community)** | **AGPLv3** | **Archived / Maintenance-Only (2026)** | Upstream `minio/minio` archived in early 2026; **do not adopt** for new deployments. |
