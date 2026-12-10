# SPEC-003: Implementation Plan

- **Specification:** [spec.md](./spec.md)
- **Lifecycle:** Phase A (Research) -> Phase A.1 (Compatibility) -> Phase B (Specification & Planning) -> Phase C (Audit) -> **Phase C.1 & D (Reconciled & Ratified — Awaiting Phase E Authorization)** -> Phase E (Implementation & Lockfiles) -> Phase F (Verification) -> Phase G (Git Integration).

---

## 1. Architecture & Monorepo Strategy

1. **Workspace Layout:** `pnpm-workspace.yaml` (`apps/*`, `packages/*`) + `turbo.json` + root `pyproject.toml` (`[tool.uv.workspace] members = ["apps/api", "apps/worker"]`). See [directory-structure.md](./architecture/directory-structure.md).
2. **Python Package Isolation:** Preserve physical paths `apps/api/src/domains/`, `apps/api/src/core/`, and `apps/worker/src/`. Use `hatchling` `[tool.hatch.build.targets.wheel.sources]` to map `src` -> `shipproof_api` and `src` -> `shipproof_worker`, preventing top-level `src` collisions in the shared root `.venv`. See [python-package-layout.md](./architecture/python-package-layout.md).
3. **Shared Packages:** `@shipproof/config-typescript`, `@shipproof/config-eslint`, `@shipproof/contracts` (Zod), `@shipproof/api-client` (typed `fetch` + Zod), and `@shipproof/ui` (Tailwind v4 + minimal primitives) exported as raw TypeScript via `transpilePackages` in `apps/web`. See [package-boundaries.md](./architecture/package-boundaries.md).

---

## 2. Toolchain & Dependency Plan

- **Development Pin:** Node.js `24.22.1` LTS, `pnpm@10.19.0`, Python `>=3.13,<3.14` (patch `3.13.1` -> `3.13.17+` before Phase E), `uv >=0.12.4`. See [toolchain-baseline.md](./research/toolchain-baseline.md).
- **TypeScript Pin:** Reject `7.0.2`; pin `typescript@~6.0.3` (fallback `^5.8.0`) to satisfy `eslint-config-next@16.5.1` and `typescript-eslint@8.75.0` (`<6.1.0`).
- **Lockfile & Audit Plan (Phase E/F):**
  - Generate `pnpm-lock.yaml` (`pnpm install`) and `uv.lock` (`uv lock` + `uv sync --locked --all-packages --no-install-workspace`) in `T05` *before* code/test execution, followed by `uv sync --locked --all-packages` in `T07.2` once `apps/api/src` and `apps/worker/src` exist; reconcile and verify `pnpm install --frozen-lockfile`, `uv lock --check`, and `uv sync --locked --all-packages` in `T13`.
  - Run `pnpm audit`, `uv run --locked pip-audit` (with `pip-audit` declared in root dev deps), and transitive license review in Phase F before Phase G.
  - Dependency updates follow `DEPENDENCY_POLICY.md` (PR-reviewed lockfile diffs + full gate pass).

---

## 3. Application Plans

- **Frontend (`apps/web`):** Minimal Next.js `16.5.1` App Router shell (`layout.tsx`, `globals.css`, `page.tsx`, `error.tsx`), Zod-validated `NEXT_PUBLIC_API_URL`, `@shipproof/api-client` health check with `loading` (`aria-busy`), `success`, and `error` (retry) states, Vitest + RTL tests, and `next build`. No marketing/dashboard/auth bloat.
- **Backend (`apps/api`):** FastAPI `create_app()`, lifespan hooks, `pydantic-settings`, `structlog` JSON logging, `X-Correlation-ID` middleware, standard `ErrorEnvelope` handler, dev CORS, and `domains/health/` (`GET /api/v1/health`) reporting only foundation service state.
- **Worker (`apps/worker`):** Separately importable `shipproof_worker` with `WorkerSettings` and deterministic `worker_status()` smoke entrypoint (`shipproof-worker-smoke`), zero Celery/Valkey runtime dependency.

---

## 4. Turborepo, Completeness & Quality Gates

- **Turborepo:** `dev`, `build`, `lint`, `typecheck`, `test`, `format:check` with explicit Python `inputs` (`pyproject.toml`, `uv.lock`, `src/**`, `tests/**`) and PS 5.1-safe portable scripts. See [task-dependency-graph.md](./architecture/task-dependency-graph.md).
- **Repository Completeness:** Preserve all `10` fixtures in `scripts/test_repo_completeness.py`; plan `SPEC-003` required-document inventory activation for Phase E/F.
- **Verification:** Execute all unit, integration, isolation, walking-skeleton, build, lint, typecheck, and governance checks in Phase F (`SPEC-005` CI integration deferred).
