# SPEC-002: Ratified Architecture Baseline (`v0.1.0` Pre-Code)

- **Status:** **`Verified and Approved for Merge`** (into `develop`; `v0.1.0` unreleased)
- **Canonical Reference:** All detailed specifications live in `specs/002-system-architecture/architecture/*.md`, `contracts/*.md`, `data/*.md`, and `traceability/*.md`.

## 1. Classification of Ratified Baseline

- **Approved Architecture:** Turborepo + pnpm + `uv`, FastAPI modular monolith (`apps/api/src/domains/`), Next.js App Router + React + TS + Tailwind + `shadcn/ui` + Lucide + TanStack + RHF + Zod + `@xyflow/react` + Recharts (`architecture/frontend-architecture.md`, `backend-architecture.md`, `monorepo-architecture.md`); Clerk behind `AuthProvider` + independent 11-role `policies.py` (`authentication-architecture.md`, `authorization-architecture.md`); internal `HTTPX` AI adapters + Pydantic v2 fail-closed ZDR + deterministic mocks (`ai-gateway-architecture.md`); tamper-evident Evidence Passport (`release-and-evidence.md`); OpenTelemetry + Structlog JSON (`observability-architecture.md`); versioned `/api/v1` + OpenAPI → `packages/api-client` (`api-architecture.md`); Docker Compose local dev & GitHub Actions quality gates (`testing-architecture.md`, `ci-quality-architecture.md`).
- **Conditional Architecture:** Hybrid PostgreSQL tenancy (`platform` + `tenant_<id>` + Enterprise `dedicated_db`, `multi-tenant-architecture.md`), SeaweedFS local object storage (`object-storage-architecture.md`), Celery + Valkey at-least-once workers (`worker-architecture.md`), PostgreSQL relational Assurance Graph + CTEs (`assurance-graph-architecture.md`), empirical benchmark plan (`research/benchmark-plan.md`), and `ARCH-RISK-001`–`016` mitigation/release-gate plan (`research/architecture-risk-register.md`).
- **Provisional & Deferred Decisions:** Deployment candidates (`Vercel`, `Render`/`AWS ECS`, Managed PG/Valkey, AWS Enterprise profile in `deployment-architecture.md`), Sentry monitoring (`DEC-11`), 5-tier commercial/quota hypotheses (`commercial-architecture.md`), and **production object-storage vendor selection (`Cloudflare R2` vs. `AWS S3` — Deferred)**.

## 2. `SPEC-003` Implementation Prerequisites

1. Human merge of `docs/002-system-architecture` into `develop`.
2. Authorization to start `SPEC-003` on `chore/003-monorepo-foundation`.
3. Pin exact tested package versions during `SPEC-003` lockfile resolution (`pnpm-lock.yaml`, `uv.lock`) without modifying `SPEC-001` invariants.
