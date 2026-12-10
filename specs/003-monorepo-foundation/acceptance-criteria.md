# SPEC-003: Acceptance Criteria & Walking Skeleton Plan

- **Specification ID:** `SPEC-003`
- **Status:** `20/20 Passed (SPEC-003-AC-011 Verified via Human-Supplied Browser & Terminal Evidence)`

---

## 1. Acceptance Criteria (`SPEC-003-AC-001` – `SPEC-003-AC-020`)

| AC ID | Criterion | Verification Method | Target Phase |
| :--- | :--- | :--- | :---: |
| `SPEC-003-AC-001` | `pnpm install --frozen-lockfile` succeeds deterministically from `pnpm-lock.yaml`. | CLI exit `0` | Phase F |
| `SPEC-003-AC-002` | `uv sync --frozen` succeeds deterministically from root `uv.lock`. | CLI exit `0` | Phase F |
| `SPEC-003-AC-003` | `apps/api` boots via `uvicorn` and `GET /api/v1/health` returns HTTP `200` matching `HealthResponseSchema`. | `pytest` + live curl | Phase F |
| `SPEC-003-AC-004` | `GET /api/v1/health` reports only foundation state (`status`, `service`, `version`, `environment`), never fake DB/S3/queue readiness. | `pytest` + schema inspection | Phase F |
| `SPEC-003-AC-005` | `apps/api` emits `X-Correlation-ID` and standard `ErrorEnvelope` JSON on unhandled/validation errors. | `pytest` negative tests | Phase F |
| `SPEC-003-AC-006` | `apps/worker` imports cleanly outside `apps/worker/src` and `worker_status()` returns structured JSON without Valkey/Celery. | `uv run` out-of-cwd test | Phase F |
| `SPEC-003-AC-007` | `apps/api` and `apps/worker` install and import together in a clean `.venv` with zero `src` package collision. | Clean venv import test | Phase F |
| `SPEC-003-AC-008` | `@shipproof/contracts` Zod schemas pass positive and negative validation tests and match FastAPI OpenAPI 3.1 schema. | `vitest` + OpenAPI parity test | Phase F |
| `SPEC-003-AC-009` | `@shipproof/api-client` handles `200`, `4xx/5xx`, malformed JSON, and `AbortController` timeout cleanly. | `vitest` unit tests | Phase F |
| `SPEC-003-AC-010` | `@shipproof/ui` exports `cn()`, Tailwind v4 `@theme` CSS, `Button`, and `StatusBadge` with semantic markup. | `vitest` + `next build` | Phase F |
| `SPEC-003-AC-011` | `apps/web` renders Foundation Status page with `loading` (`aria-busy`), `success`, and `error` (backend down) states. | `vitest` + RTL + live E2E | Phase F |
| `SPEC-003-AC-012` | `pnpm build` (`turbo build`) builds `packages/*` and `apps/web` (`next build`) with exit `0`. | CLI exit `0` | Phase F |
| `SPEC-003-AC-013` | `pnpm lint` (`eslint` + `ruff check`) and `pnpm format:check` (`prettier --check` + `ruff format --check`) pass with `0` errors. | CLI exit `0` | Phase F |
| `SPEC-003-AC-014` | `pnpm typecheck` (`tsc --noEmit` + `mypy --strict`) passes with `0` errors. | CLI exit `0` | Phase F |
| `SPEC-003-AC-015` | `pnpm test` (`vitest` + `pytest`) passes all unit/component/smoke tests deterministically offline. | CLI exit `0` | Phase F |
| `SPEC-003-AC-016` | `[tool.importlinter]` passes (`uv run lint-imports`) enforcing `apps/api/src/domains/` boundaries. | CLI exit `0` | Phase F |
| `SPEC-003-AC-017` | Turborepo cache invalidates when `pyproject.toml`, `uv.lock`, or Python `src/**` changes (no stale Python passes). | Cache invalidation test | Phase F |
| `SPEC-003-AC-018` | All workspace scripts execute cleanly on Windows PowerShell `5.1` without `&&`/`||` syntax failures. | PS 5.1 execution | Phase F |
| `SPEC-003-AC-019` | `pnpm audit`, `pip-audit`, and license review report `0` AGPL/GPL/SSPL packages and `0` unmitigated High/Critical CVEs. | Security/license audit | Phase F |
| `SPEC-003-AC-020` | `verify_governance.py`, `verify_spec_001.py`, `verify_spec_002.py`, `verify_spec_003.py`, and `verify_repo_completeness.py` pass with `0` errors and `<= 999` lines/file. | Validator suite | Phase F |

---

## 2. End-to-End Walking Skeleton Acceptance Sequence (10 Steps)

*(Ports: `apps/api` on `http://127.0.0.1:8000`, `apps/web` on `http://127.0.0.1:3000`; readiness timeout `30s` per process; cleanup terminates **only** PIDs started for this test.)*

1. Start `apps/api` (`uv run --locked uvicorn shipproof_api.main:app --host 127.0.0.1 --port 8000`).
2. Request `GET http://127.0.0.1:8000/api/v1/health` directly and verify HTTP `200` + `X-Correlation-ID`.
3. Validate the JSON payload against `@shipproof/contracts` `HealthResponseSchema`.
4. Start `apps/web` (`next dev` or `next start`) on `http://127.0.0.1:3000`.
5. Open `http://127.0.0.1:3000` and verify live backend state (`ok`, `shipproof-api`, `0.1.0`) is displayed.
6. Stop `apps/api`.
7. Refresh/re-check `apps/web` and verify graceful `error` state (backend unavailable) with retry control and zero uncaught crash.
8. Restart `apps/api` and trigger retry in `apps/web` to verify recovery to `ok`.
9. Execute `apps/worker` smoke entrypoint (`uv run --package shipproof-worker python -m ...`) and verify structured JSON output.
10. Run `pnpm lint`, `pnpm format:check`, `pnpm typecheck`, `pnpm test`, and `pnpm build` (full production build).
