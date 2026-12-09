# ADR-001: Turborepo Monorepo & Modular Monolith Backend

- **Status:** Accepted (Conditional) — `DEC-01` Accepted; `DEC-06` (Celery + Valkey) Accepted (Conditional) (`SPEC-002` Phase D, Product Owner Authorization `2026-12-09`)
- **Canonical Backend Layout:** `apps/api/src/domains/` (validated in `SPEC-003`/`005`; worker/broker reliability validated in `SPEC-004`/`015`, at-least-once + idempotency).
- **Date:** 2026-12-09
- **Deciders:** Principal Software Architect, Senior Full Stack Engineer, DevSecOps Engineer

## Context

ShipProof spans a Next.js web application, a Python/FastAPI backend, asynchronous Celery workers, shared TypeScript contracts, and infrastructure/testing assets. Early-stage microservices would introduce distributed deployment overhead, network serialization bugs, and slow cross-domain refactoring.

## Decision

1. **Monorepo:** Use **Turborepo + pnpm workspaces** with top-level `apps/`, `packages/`, `infrastructure/`, `docs/`, `scripts/`, `tests/`, and `.agents/skills/`.
2. **Backend:** Use a **modular monolith** in `apps/api` (FastAPI + Python) organized strictly by business domain (`tenancy`, `auth`, `applications`, `discovery`, `requirements`, `assurance`, `findings`, `qa`, `passports`, `ai_gateway`, `storage`), with separate **Celery workers** in `apps/worker` for long-running scans, Playwright runs, and LLM jobs.
3. **File Size Governance:** No manually maintained source file may exceed 1,000 lines (target 100–400 lines).

## Consequences

- **Positive:** Fast local dev, atomic cross-stack PRs, clear domain boundaries that can be extracted into services later if needed.
- **Negative:** Requires strict import linting (e.g., Ruff/import-linter) to prevent circular dependencies between domain modules.
