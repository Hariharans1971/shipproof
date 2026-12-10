# SPEC-003 Phase E & F: Implementation & Runtime Verification Report

- **Date:** `2026-12-10`
- **Branch / Base:** `chore/003-monorepo-foundation` / `f700812`
- **Status:** **Implementation Complete; Automated & HTTP Gates Passed; Live Interactive Browser Check Pending Manual Verification**

---

## 1. Verified Runtime & Toolchain Versions
- **Node.js:** `v24.22.1` | **pnpm:** `10.19.0` | **Turborepo:** `2.11.14`
- **Python (`.venv`):** `3.13.15` (`uv`-managed `cpython-3.13.15-windows-x86_64-none`) | **uv:** `0.12.4` | **setuptools:** `84.2.1`
- **TypeScript:** `6.0.3` | **ESLint:** `9.39.5` | **Next.js:** `16.5.1` | **React:** `19.3.1` | **Tailwind CSS:** `4.3.5` | **Vitest:** `5.1.2`
- **FastAPI:** `0.166.0` | **Pydantic:** `2.14.4` | **Uvicorn:** `0.56.0` | **Pytest:** `9.2.0` | **Ruff:** `0.17.6` | **mypy:** `2.4.1`

## 2. Automated Test, Build & Audit Summary
- **Python (`uv run --locked pytest`):** `14 passed, 0 failed` (`apps/api` `7` tests, `apps/worker` `4` tests, `tests/test_openapi_zod_parity.py` `1` test, `tests/test_python_isolation.py` `2` tests).
- **JS/TS (`vitest` via `pnpm test`):** `10 passed, 0 failed` (`@shipproof/contracts` `5` tests, `@shipproof/api-client` `5` tests, `@shipproof/ui` `2` tests, `apps/web` `2` tests — note `contracts` ran `5` tests).
- **Production Build (`pnpm build`):** Exit `0`; `next build` compiled and prerendered `/` without a live backend; verified `@shipproof/ui` Tailwind classes (`.bg-blue-600`, `.bg-emerald-950`, `.bg-rose-950`) in `apps/web/.next/static/chunks/*.css`.
- **Turborepo Cache Invalidation (`9` targets):** `9/9` targets verified (`hash changed: True`).
- **Vulnerability & License Audits:** `pnpm audit` (`0` vulnerabilities), `uv run --locked pip-audit` (`0` vulnerabilities across `63` third-party packages; local `shipproof-api`/`shipproof-worker` skipped as non-PyPI), `0` `AGPL`/`GPL`/`SSPL` transitive dependencies.

## 3. Live Walking Skeleton & Browser Limitation
- `uvicorn shipproof_api.main:app --host 127.0.0.1 --port 8000` returned HTTP `200` on `/api/v1/health` and `/openapi.json`.
- `pnpm --filter web start` (`:3000`) returned HTTP `200` containing `Monorepo Walking Skeleton`.
- `uv run --locked shipproof-worker-smoke` returned valid structured JSON (`broker_required: false`, exit `0`).
- **Browser Subagent Limitation:** Chrome DevTools remote debugging was unavailable (`DevToolsActivePort ENOENT`), so interactive browser visual/retry verification (`SPEC-003-AC-011` live browser steps 5–8) remains **Pending Manual Browser Verification** (not substituted with HTTP curl). Test-owned daemon processes (`:8000`, `:3000`) were cleanly terminated.
