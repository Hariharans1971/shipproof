# SPEC-003: Test Plan (Positive, Negative & Edge Cases)

> **Status:** Planned for Phase F (no runtime tests executed in Phase B). Linux CI execution is deferred to `SPEC-005`.

| Area | Positive Cases | Negative & Edge Cases | Tooling |
| :--- | :--- | :--- | :--- |
| **App Startup & Env** | Valid `.env` boots `apps/api` and `apps/web` | Missing/invalid `NEXT_PUBLIC_API_URL` or `API_PORT` fails fast with clear validation error | `pytest`, `vitest` |
| **Health & Error Contract** | `GET /api/v1/health` returns `200`, `X-Correlation-ID`, and exact foundation fields | Unhandled/404/422 errors return `ErrorEnvelope` JSON without stack trace leaks; no fake DB/S3 flags | `pytest`, `httpx` |
| **API Client** | Valid `200` JSON passes `HealthResponseSchema` | Non-2xx `ErrorEnvelope`, malformed JSON, `AbortController` timeout, and network-down return typed `ApiClientError` | `vitest` |
| **Frontend & A11y** | Renders `loading` (`aria-busy`), `success`, and `error` (Retry) states | Backend unreachable shows graceful error UI; semantic headings, landmarks, and keyboard-focusable Retry | `vitest` + RTL |
| **Worker Smoke** | `worker_status()` returns structured JSON; `shipproof-worker-smoke` exits `0` | Invalid `WorkerSettings` fails fast; zero Valkey/Celery dependency | `pytest` |
| **Python Isolation** | Both `shipproof_api` and `shipproof_worker` import in clean `.venv` from external temp dir | Empty `PYTHONPATH` + out-of-repo `cwd` detects accidental `src` or `cwd` reliance | `uv run` |
| **Import Boundaries** | `uv run lint-imports` passes on `apps/api` | Cross-domain `repository`/`models` import fails `import-linter` | `import-linter` |
| **Shared Packages** | `packages/contracts`, `api-client`, `ui` export cleanly; OpenAPI matches Zod | Prohibited cross-layer imports caught by ESLint/`tsc` | `vitest`, `tsc`, `eslint` |
| **Reproducibility & Turbo** | `pnpm install --frozen-lockfile` & `uv sync --frozen`; Turbo caches unchanged tasks | Editing `apps/api/src/main.py` invalidates Turbo cache (no stale Python pass); PS 5.1 clean | `pnpm`, `uv`, `turbo` |
| **Repo Completeness** | `10/10` existing fixtures + `SPEC-003` planned inventory (Phase E/F) | Planned regression cases: deleted `SPEC-003` doc, ignored doc, future-spec draft vs older ref, unstaged doc, committed inventory mismatch | `verify_repo_completeness.py` |
