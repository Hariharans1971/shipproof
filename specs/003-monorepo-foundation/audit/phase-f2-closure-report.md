# SPEC-003 Phase F.2 Focused Closure Report

**Date:** `2026-12-10`  
**Branch:** `chore/003-monorepo-foundation`  
**Base HEAD:** `f700812`  
**Status:** Phase F.3 Final Acceptance Complete (`T14.1` & `SPEC-003-AC-011` Closed via Human-Supplied Browser & Terminal Evidence; Pending Phase G Git Integration)

---

## 1. Frontend Connectivity Investigation & Browser Evidence

- **Human-Supplied Browser & Terminal Evidence (Screenshots + FastAPI Logs):**
  - Frontend rendered successfully.
  - Initial `Connected` state: Status `ok`, Service `shipproof-api`, Version `0.1.0`, Environment `development`.
  - Backend shutdown → `Unavailable` status displayed with `NETWORK_ERROR: Unable to reach API server` and `Retry Connection` button.
  - Backend restart (process ID `22956`) → `Connected` status restored with `HTTP 200 OK` after recovery.
  - *(Recorded strictly as human-supplied browser and terminal evidence, not automated browser-agent execution.)*
- **Code & Configuration Audit:**
  - `apps/web/src/lib/env.ts` defaults `NEXT_PUBLIC_API_URL` to `http://127.0.0.1:8000`.
  - `apps/api/src/core/config.py` and `apps/api/src/main.py` configure `CORSMiddleware` with `allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"]`, `allow_methods=["GET", "OPTIONS"]`, `allow_headers=["Content-Type", "X-Correlation-ID"]`, and `expose_headers=["X-Correlation-ID"]`.
  - `packages/api-client/src/client.ts` enforces a `5000ms` `AbortController` timeout and maps network/CORS failures to `ApiClientError("NETWORK_ERROR")`.
- **Root Cause of Earlier `Checking...` Screenshot:** `apps/web/src/app/page.tsx` is statically prerendered (`x-nextjs-prerender: 1`) with `HealthStatusCard` initialized in `{ kind: "loading" }` (`Checking...`), transitioning to `Connected` after client hydration and `useEffect` completion.
- **Live HTTP/CORS Probe:** `curl.exe` against `http://127.0.0.1:8000/api/v1/health` with `Origin: http://localhost:3000` returned `200 OK` and `access-control-allow-origin: http://localhost:3000`; `OPTIONS` preflight returned `200 OK`; `http://localhost:3000/` returned `200 OK`.

---

## 2. `.tsbuildinfo` Git Exclusion

- Added `*.tsbuildinfo` to [`.gitignore`](../../../.gitignore).
- Verified with `git check-ignore -v apps/web/tsconfig.tsbuildinfo` → `.gitignore:33:*.tsbuildinfo	apps/web/tsconfig.tsbuildinfo`.

---

## 3. Turborepo `outputs` Reconciliation

- Root [`turbo.json`](../../../turbo.json): Set `"outputs": []` on `build`, `lint`, `typecheck`, `test`, and `format:check` for packages/Python tasks that intentionally produce no files.
- Package override `apps/web/turbo.json`: Preserved `"outputs": [".next/**", "!.next/cache/**"]` for `build` and `"outputs": ["tsconfig.tsbuildinfo"]` for `typecheck`.
- Uncached `pnpm exec turbo run lint typecheck test build --force` completed `24/24` tasks (`exit=0`) with **zero** `no output files found` warnings.

---

## 4. `verify_spec_003.py` Task-Count Defect & Regression Fixtures

- **Root Cause:** `scripts/verify_spec_003.py` matched both checked (`[x]`) and unchecked (`[ ]`) tasks in `task_blocks` and printed the total (`33`) labeled as `(unchecked)`.
- **Fix:** Updated [`scripts/verify_spec_003.py`](../../../scripts/verify_spec_003.py) to report `tasks_total / tasks_completed / tasks_pending` (`33 / 31 / 2`: `T14.1` and `T16.1` pending).
- **Regression Fixtures:** Added `test_17_reports_accurate_task_counts` and `test_18_detects_changed_pending_task_count` to [`scripts/test_spec_003_validators.py`](../../../scripts/test_spec_003_validators.py); `18/18` fixtures passed.

---

## 5. `esbuild` Clean-Install Reproducibility (Windows Verified, Linux Deferred)

- **Windows Clean Install:** Executed `pnpm install --frozen-lockfile --strict-peer-dependencies` in a fresh temporary Windows workspace containing only manifests and `@shipproof/contracts` sources (`exit=0`). Even with pnpm `10.19.0` reporting `Ignored build scripts: esbuild.`, pnpm resolved and installed `@esbuild+win32-x64@0.28.2`, and `pnpm --filter @shipproof/contracts test` (`vitest v5.1.2`) passed `5/5` tests (`exit=0`). No lifecycle-script allowlist is required.
- **Linux Clean Install:** Remains **explicitly deferred** to `SPEC-004` (Docker) / `SPEC-005` (Linux CI) because local verification ran on Windows.

---

## 6. Documented Exceptions Preserved (No Production Claim)

- **Python Runtime (`3.13.15`):** Conditionally retained for local SPEC-003 development only; production runtime review remains required for `SPEC-004`, `SPEC-005`, and `SPEC-068`.
- **ESLint (`9.39.5`):** Retained as a local compatibility exception for `eslint-config-next@16.5.1` / `typescript@6.0.3` peer alignment; not claimed as production-ready.
