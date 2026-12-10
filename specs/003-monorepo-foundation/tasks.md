# SPEC-003: Implementation Tasks (`T01` – `T16`)

> **Status:** All implementation tasks remain **unchecked (`[ ]`)** until Phase D explicit human implementation approval.
> **Operational Rule:** Manifest creation (`T02`–`T04`) precedes initial dependency resolution (`T05`), which precedes all executable lint/type/test/build tasks (`T06`–`T14`). Never use semicolon-chained multi-gate commands in PowerShell 5.1; run each gate individually or via a fail-fast runner.

---

## T01 — Environment and Toolchain Preparation

- [x] **T01.1: Verify & Patch Python 3.13 Runtime**
  - **Reqs:** `SPEC-003-FR-001`, `SPEC-003-NFR-001` | **Deps:** None | **Parallel:** Yes (with `T01.2`)
  - **Files:** `.python-version`
  - **Instructions:** Provision Python `3.13.17+` (`uv python install 3.13` or official Windows binary installer without breaking system Python) and pin `3.13` in `.python-version`.
  - **Verify:** `uv run python --version`
  - **Expected:** Python `3.13.17` or `3.13.18` (`<3.14`). **AC:** `SPEC-003-AC-002`.
  - **On Failure:** Halt Phase E if `3.13.17+` cannot be provisioned cleanly.

- [x] **T01.2: Verify Node.js, pnpm & uv Baseline**
  - **Reqs:** `SPEC-003-FR-001` | **Deps:** None | **Parallel:** Yes (with `T01.1`)
  - **Files:** `.nvmrc`
  - **Instructions:** Pin `24.22.1` in `.nvmrc`; confirm `node -v`, `pnpm -v` (`10.19.0`), and `uv --version` (`0.12.4+`) individually.
  - **Verify:** Run `node -v`, `pnpm -v`, and `uv --version` as separate commands.
  - **Expected:** `v24.22.1`, `10.19.0`, `0.12.4+`. **AC:** `SPEC-003-AC-001`.
  - **On Failure:** Report exact version mismatch and stop.

## T02 — Root Monorepo Configuration (Manifests Only)

- [x] **T02.1: Create Root `package.json`, `pnpm-workspace.yaml` & `turbo.json` Draft**
  - **Reqs:** `SPEC-003-FR-001`, `SPEC-003-FR-011`, `SPEC-003-NFR-001` | **Deps:** `T01.2` | **Parallel:** No
  - **Files:** `package.json`, `pnpm-workspace.yaml`, `turbo.json`
  - **Instructions:** Set `"private": true`, `"packageManager": "pnpm@10.19.0"`, `"engines": { "node": ">=24.22.1 <25" }`, root Turbo scripts (`dev`, `build`, `lint`, `typecheck`, `test`, `format:check`), `packages: ["apps/*", "packages/*"]`, and `$TURBO_DEFAULT$` + `$TURBO_ROOT$/...` inputs.
  - **Verify:** `node -e "JSON.parse(require('fs').readFileSync('package.json','utf8'))"`
  - **Expected:** Valid JSON, zero PS 5.1-incompatible shell syntax. **AC:** `SPEC-003-AC-001`, `SPEC-003-AC-018`.
  - **On Failure:** Fix JSON/YAML syntax before `T03`.

- [x] **T02.2: Create Root Formatting Config**
  - **Reqs:** `SPEC-003-FR-001`, `SPEC-003-NFR-004` | **Deps:** `T02.1` | **Parallel:** Yes (with `T02.3`)
  - **Files:** `.prettierrc`, `.prettierignore`
  - **Instructions:** Configure Prettier defaults (LF) and ignore `.next/`, `dist/`, `.venv/`, `uv.lock`, `pnpm-lock.yaml`.
  - **Verify:** `node -e "JSON.parse(require('fs').readFileSync('.prettierrc','utf8'))"`
  - **Expected:** Valid JSON config (executable `prettier` check runs after `T05`). **AC:** `SPEC-003-AC-013`.
  - **On Failure:** Align `.prettierrc` with `.editorconfig`.

- [x] **T02.3: Create Root `.env.example`**
  - **Reqs:** `SPEC-003-FR-001`, `SPEC-003-NFR-005` | **Deps:** `T02.1` | **Parallel:** Yes (with `T02.2`)
  - **Files:** `.env.example`
  - **Instructions:** Document non-secret defaults (`APP_ENV=development`, `API_PORT=8000`, `NEXT_PUBLIC_API_URL=http://localhost:8000`, `CORS_ORIGINS=["http://localhost:3000"]`).
  - **Verify:** `python scripts/verify_governance.py`
  - **Expected:** `Secret pattern hits: 0`. **AC:** `SPEC-003-AC-020`.
  - **On Failure:** Remove any secret-like placeholder tokens.

## T03 — Shared TypeScript and ESLint Manifests

- [x] **T03.1: Create `@shipproof/config-typescript` Manifests**
  - **Reqs:** `SPEC-003-FR-002`, `SPEC-003-NFR-003` | **Deps:** `T02.1` | **Parallel:** Yes (with `T03.2`)
  - **Files:** `packages/config-typescript/{package.json,base.json,nextjs.json,react-library.json}`
  - **Instructions:** Enforce `strict: true`, `noUncheckedIndexedAccess: true`, `typescript@~6.0.3` devDep, and Next.js/React module resolution.
  - **Verify:** `node -e "for (const f of ['package.json','base.json','nextjs.json','react-library.json']) JSON.parse(require('fs').readFileSync('packages/config-typescript/'+f,'utf8'))"`
  - **Expected:** Valid JSON presets. **AC:** `SPEC-003-AC-014`.
  - **On Failure:** Adjust tsconfig inheritance paths.

- [x] **T03.2: Create `@shipproof/config-eslint` Manifests**
  - **Reqs:** `SPEC-003-FR-002`, `SPEC-003-NFR-004` | **Deps:** `T02.1` | **Parallel:** Yes (with `T03.1`)
  - **Files:** `packages/config-eslint/{package.json,base.mjs,nextjs.mjs,react-internal.mjs}`
  - **Instructions:** Declare `eslint@^10.16.0`, `typescript-eslint@^8.75.0`, `eslint-config-next@^16.5.1`, and flat configs.
  - **Verify:** `node -e "JSON.parse(require('fs').readFileSync('packages/config-eslint/package.json','utf8'))"`
  - **Expected:** Valid JSON manifest (lint execution runs after `T05`). **AC:** `SPEC-003-AC-013`.
  - **On Failure:** Fix manifest JSON or config exports.

## T04 — Python Workspace, Package Isolation & App Manifests

- [x] **T04.1: Create Root `pyproject.toml`**
  - **Reqs:** `SPEC-003-FR-003`, `SPEC-003-FR-014`, `SPEC-003-NFR-003`, `SPEC-003-NFR-004` | **Deps:** `T01.1` | **Parallel:** No
  - **Files:** `pyproject.toml`
  - **Instructions:** Configure `[tool.uv.workspace] members = ["apps/api", "apps/worker"]`, `[dependency-groups] dev` (`pytest`, `pytest-asyncio`, `ruff`, `mypy`, `import-linter`, `httpx`, `pip-audit`), `[tool.ruff]`, `[tool.mypy]`, `[tool.pytest.ini_options]`, and `[tool.importlinter]`.
  - **Verify:** `python -c "import tomllib; tomllib.load(open('pyproject.toml','rb'))"`
  - **Expected:** Valid TOML. **AC:** `SPEC-003-AC-002`, `SPEC-003-AC-016`.
  - **On Failure:** Fix TOML syntax or tool tables.

- [x] **T04.2: Create `apps/api/pyproject.toml` & Thin Wrapper (`shipproof-api`)**
  - **Reqs:** `SPEC-003-FR-003`, `SPEC-003-FR-011` | **Deps:** `T04.1`, `T02.1` | **Parallel:** Yes (with `T04.3`, `T04.4`)
  - **Files:** `apps/api/pyproject.toml`, `apps/api/package.json`
  - **Instructions:** Set `name = "shipproof-api"`, `hatchling` backend, `[tool.hatch.build.targets.wheel.sources] "src" = "shipproof_api"`, deps (`fastapi`, `uvicorn[standard]`, `pydantic`, `pydantic-settings`, `structlog`), and `uv run --locked` Turbo wrapper.
  - **Verify:** `python -c "import tomllib; tomllib.load(open('apps/api/pyproject.toml','rb'))"`
  - **Expected:** Valid TOML mapping `src` -> `shipproof_api`. **AC:** `SPEC-003-AC-007`.
  - **On Failure:** Fix hatchling source mapping.

- [x] **T04.3: Create `apps/worker/pyproject.toml` & Thin Wrapper (`shipproof-worker`)**
  - **Reqs:** `SPEC-003-FR-003`, `SPEC-003-FR-011` | **Deps:** `T04.1`, `T02.1` | **Parallel:** Yes (with `T04.2`, `T04.4`)
  - **Files:** `apps/worker/pyproject.toml`, `apps/worker/package.json`
  - **Instructions:** Set `name = "shipproof-worker"`, `hatchling` backend, `[tool.hatch.build.targets.wheel.sources] "src" = "shipproof_worker"`, `[project.scripts] shipproof-worker-smoke = "shipproof_worker.main:cli"`, deps (`pydantic`, `pydantic-settings`, `structlog`), and `uv run --locked` Turbo wrapper.
  - **Verify:** `python -c "import tomllib; tomllib.load(open('apps/worker/pyproject.toml','rb'))"`
  - **Expected:** Valid TOML mapping `src` -> `shipproof_worker`. **AC:** `SPEC-003-AC-006`, `SPEC-003-AC-007`.
  - **On Failure:** Fix hatchling source mapping.

- [x] **T04.4: Create Shared JS Package & `apps/web` `package.json` Manifests**
  - **Reqs:** `SPEC-003-FR-004`, `SPEC-003-FR-008`, `SPEC-003-FR-009`, `SPEC-003-FR-010` | **Deps:** `T03.1`, `T03.2` | **Parallel:** Yes (with `T04.2`, `T04.3`)
  - **Files:** `packages/{contracts,api-client,ui}/package.json`, `apps/web/package.json`
  - **Instructions:** Declare all runtime and devDependencies (`zod`, `next`, `react`, `react-dom`, `tailwindcss`, `@tailwindcss/postcss`, `lucide-react`, `vitest`, `@testing-library/react`, `jsdom`, `@vitejs/plugin-react`, `@types/react`, `@types/react-dom`, `@types/node`, `typescript@~6.0.3`).
  - **Verify:** `node -e "for (const p of ['packages/contracts','packages/api-client','packages/ui','apps/web']) JSON.parse(require('fs').readFileSync(p+'/package.json','utf8'))"`
  - **Expected:** Valid JSON manifests. **AC:** `SPEC-003-AC-001`.
  - **On Failure:** Fix workspace dependency specifiers (`workspace:*`).

## T05 — Initial Dependency Resolution and Lockfile Generation

- [x] **T05.1: Resolve JS/TS Dependencies & Generate `pnpm-lock.yaml`**
  - **Reqs:** `SPEC-003-FR-013` | **Deps:** `T02.2`, `T03.1`, `T03.2`, `T04.4` | **Parallel:** Yes (with `T05.2`)
  - **Files:** `pnpm-lock.yaml`
  - **Instructions:** Run `pnpm install` to resolve all JS/TS workspace dependencies and generate `pnpm-lock.yaml`.
  - **Verify:** `pnpm install --frozen-lockfile`
  - **Expected:** Exit `0`, clean peer resolution (verify `eslint@10` + `eslint-config-next` + `typescript@~6.0.3`). **AC:** `SPEC-003-AC-001`.
  - **On Failure:** Inspect peer conflicts; apply approved fallback (`^5.8.0` / `eslint@9.x`) only with recorded justification.

- [x] **T05.2: Resolve Python Workspace & Install Third-Party Dependencies**
  - **Reqs:** `SPEC-003-FR-013` | **Deps:** `T04.2`, `T04.3` | **Parallel:** Yes (with `T05.1`)
  - **Files:** `uv.lock`, `.venv/` (gitignored)
  - **Instructions:** Run `uv lock` to generate root `uv.lock`, then `uv sync --locked --all-packages --no-install-workspace` to install third-party dependencies before `apps/api/src` and `apps/worker/src` exist.
  - **Verify:** `uv lock --check`
  - **Expected:** Exit `0`, root `uv.lock` created and third-party deps synced into `.venv/`. **AC:** `SPEC-003-AC-002`.
  - **On Failure:** Reconcile Python dependency constraints across workspace members.

## T06 — Shared Contracts & FastAPI Foundation

- [x] **T06.1: Implement `@shipproof/contracts` Schemas & Unit Tests**
  - **Reqs:** `SPEC-003-FR-004` | **Deps:** `T05.1` | **Parallel:** Yes (with `T06.2`)
  - **Files:** `packages/contracts/{tsconfig.json,src/index.ts,src/health.ts,src/errors.ts,src/__tests__/contracts.test.ts}`
  - **Instructions:** Implement `HealthResponseSchema`, `ErrorEnvelopeSchema`, `ServiceStatus`, and Vitest unit tests.
  - **Verify:** `pnpm --filter @shipproof/contracts test`
  - **Expected:** Zero `tsc` errors, all contract unit tests pass. **AC:** `SPEC-003-AC-008`.
  - **On Failure:** Fix Zod v4 schema definitions.

- [x] **T06.2: Implement `apps/api` Core (`main.py`, `core/`, `adapters/`)**
  - **Reqs:** `SPEC-003-FR-005`, `SPEC-003-NFR-005` | **Deps:** `T05.2` | **Parallel:** Yes (with `T06.1`)
  - **Files:** `apps/api/src/{__init__.py,main.py,core/__init__.py,core/config.py,core/logging.py,core/errors.py,adapters/__init__.py}`
  - **Instructions:** Implement `create_app()`, `lifespan`, `ApiSettings`, `structlog` JSON logger with secret redaction, `X-Correlation-ID` validation (`^[A-Za-z0-9._-]{1,64}$`), `ErrorEnvelope` handlers, and dev CORS.
  - **Verify:** `uv run --locked mypy apps/api/src`
  - **Expected:** Zero `mypy --strict` errors. **AC:** `SPEC-003-AC-003`, `SPEC-003-AC-005`.
  - **On Failure:** Fix ASGI middleware or Pydantic Settings typing.

- [x] **T06.3: Implement `apps/api/src/domains/health/`**
  - **Reqs:** `SPEC-003-FR-006`, `SPEC-003-FR-012`, `SPEC-003-FR-014` | **Deps:** `T06.2` | **Parallel:** No
  - **Files:** `apps/api/src/domains/{__init__.py,health/__init__.py,health/schemas.py,health/router.py}`
  - **Instructions:** Implement `HealthResponse` and `GET /api/v1/health` returning actual foundation state only (`status="ok"`, `service="shipproof-api"`, `version="0.1.0"`, `environment`).
  - **Verify:** `uv run --locked ruff check apps/api/src`
  - **Expected:** Zero Ruff errors. **AC:** `SPEC-003-AC-003`, `SPEC-003-AC-004`.
  - **On Failure:** Align schema with `contracts/health-api.md`.

## T07 — Worker Foundation

- [x] **T07.1: Implement `apps/worker/src/{__init__.py,config.py,main.py}`**
  - **Reqs:** `SPEC-003-FR-007` | **Deps:** `T05.2` | **Parallel:** Yes (with `T06.1`, `T06.2`)
  - **Files:** `apps/worker/src/{__init__.py,config.py,main.py}`
  - **Instructions:** Implement `WorkerSettings` (`pydantic-settings`), deterministic `worker_status()`, and `cli()` (zero Celery/Valkey dependency; non-zero exit on invalid config).
  - **Verify:** `uv run --locked ruff check apps/worker/src`
  - **Expected:** Zero Ruff errors. **AC:** `SPEC-003-AC-006`.
  - **On Failure:** Fix syntax or `WorkerSettings` typing.

- [x] **T07.2: Install Both Workspace Packages (`--all-packages`)**
  - **Reqs:** `SPEC-003-FR-003`, `SPEC-003-FR-007` | **Deps:** `T06.3`, `T07.1` | **Parallel:** No
  - **Files:** `.venv/` (gitignored)
  - **Instructions:** Run `uv sync --locked --all-packages` now that `apps/api/src` and `apps/worker/src` exist, installing both `shipproof-api` and `shipproof-worker` distributions into `.venv/`.
  - **Verify:** `uv run --locked shipproof-worker-smoke`
  - **Expected:** Structured JSON output, exit `0`. **AC:** `SPEC-003-AC-006`, `SPEC-003-AC-007`.
  - **On Failure:** Check Hatchling `sources` mapping in `pyproject.toml`.

## T08 — Shared API Client

- [x] **T08.1: Implement `@shipproof/api-client` & Unit Tests**
  - **Reqs:** `SPEC-003-FR-008` | **Deps:** `T06.1` | **Parallel:** No
  - **Files:** `packages/api-client/{tsconfig.json,src/index.ts,src/client.ts,src/errors.ts,src/__tests__/client.test.ts}`
  - **Instructions:** Implement `createApiClient`, `getHealth`, `AbortController` timeout (`5000ms`), `HealthResponseSchema` validation, `ApiClientError`, and Vitest unit tests (`200`, `4xx/5xx`, malformed JSON, network failure, timeout).
  - **Verify:** `pnpm --filter @shipproof/api-client test`
  - **Expected:** Zero `tsc` errors, all client tests pass. **AC:** `SPEC-003-AC-009`.
  - **On Failure:** Fix fetch/AbortSignal types or error classification.

## T09 — Shared UI Primitives

- [x] **T09.1: Implement `@shipproof/ui` Tailwind v4 Base & Primitives**
  - **Reqs:** `SPEC-003-FR-009`, `SPEC-003-NFR-008` | **Deps:** `T05.1` | **Parallel:** Yes (with `T08.1`)
  - **Files:** `packages/ui/{tsconfig.json,eslint.config.mjs,src/index.ts,src/lib/utils.ts,src/styles.css,src/components/button.tsx,src/components/status-badge.tsx}`
  - **Instructions:** Export `cn()`, Tailwind v4 `@theme` CSS, and semantic, keyboard-accessible `Button` and `StatusBadge` primitives.
  - **Verify:** `pnpm --filter @shipproof/ui lint`
  - **Expected:** Zero ESLint/`tsc` errors. **AC:** `SPEC-003-AC-010`.
  - **On Failure:** Fix React 19 types or a11y lint rules.

## T10 — Next.js Foundation

- [x] **T10.1: Implement `apps/web` Config, Env & App Router Shell**
  - **Reqs:** `SPEC-003-FR-010`, `SPEC-003-NFR-005`, `SPEC-003-NFR-008` | **Deps:** `T08.1`, `T09.1` | **Parallel:** No
  - **Files:** `apps/web/{next.config.ts,tsconfig.json,eslint.config.mjs,postcss.config.mjs,vitest.config.ts,src/lib/env.ts,src/app/layout.tsx,src/app/globals.css,src/app/page.tsx,src/app/error.tsx,src/components/health-status-card.tsx}`
  - **Instructions:** Configure `transpilePackages`, Zod `NEXT_PUBLIC_API_URL`, `@source "../../../../packages/ui/src";` in `globals.css`, Server Component `page.tsx`, and `'use client'` `HealthStatusCard` (`loading` `aria-busy`, `success`, `error` + Retry) so `next build` requires no live API; verify built CSS includes `@shipproof/ui` utility classes.
  - **Verify:** `pnpm --filter web build`
  - **Expected:** `next build` exits `0`. **AC:** `SPEC-003-AC-011`, `SPEC-003-AC-012`.
  - **On Failure:** Fix RSC/client boundary or Tailwind `@source` scanning.

- [x] **T10.2: Add `apps/web` Vitest + RTL Component Tests**
  - **Reqs:** `SPEC-003-FR-010`, `SPEC-003-NFR-007` | **Deps:** `T10.1` | **Parallel:** No
  - **Files:** `apps/web/src/__tests__/page.test.tsx`
  - **Instructions:** Test `loading`, `success`, and `error` + Retry states with mocked `getHealth()`.
  - **Verify:** `pnpm --filter web test`
  - **Expected:** All component tests pass. **AC:** `SPEC-003-AC-011`, `SPEC-003-AC-015`.
  - **On Failure:** Verify `jsdom` + `@vitejs/plugin-react` setup.

## T11 — Turborepo Integration & Cross-Platform Verification

- [x] **T11.1: Validate Turborepo Task Graph & Wrapper Scripts (`--dry`)**
  - **Reqs:** `SPEC-003-FR-011`, `SPEC-003-NFR-001` | **Deps:** `T07.2`, `T10.2` | **Parallel:** No
  - **Files:** `turbo.json` (if tuning needed)
  - **Instructions:** Validate Turborepo task graph, `$TURBO_ROOT$` inputs, and PS 5.1 wrapper discovery (`pnpm turbo build lint typecheck test format:check --dry=json`) without prematurely claiming full test completion prior to `T12`.
  - **Verify:** `pnpm turbo build lint typecheck test format:check --dry=json`
  - **Expected:** Exit `0`, all workspace packages discovered cleanly. **AC:** `SPEC-003-AC-018`.
  - **On Failure:** Fix `turbo.json` or `apps/*/package.json` wrapper discovery.

## T12 — Automated, Parity, Isolation & Cache Tests

- [x] **T12.1: Add & Run FastAPI Unit, Error & OpenAPI-to-Zod Parity Tests**
  - **Reqs:** `SPEC-003-FR-005`, `SPEC-003-FR-006`, `SPEC-003-FR-012`, `SPEC-003-NFR-007` | **Deps:** `T06.1`, `T07.2` | **Parallel:** Yes (with `T12.2`)
  - **Files:** `apps/api/src/domains/health/tests/test_health.py`, `apps/api/src/tests/test_app.py`, `tests/test_openapi_zod_parity.py`
  - **Instructions:** Test `/api/v1/health`, `X-Correlation-ID` sanitization, `ErrorEnvelope` redaction, invalid config, and executable OpenAPI `/openapi.json` vs actual `@shipproof/contracts` Zod schema parity.
  - **Verify:** `uv run --locked pytest apps/api tests/test_openapi_zod_parity.py`
  - **Expected:** `100%` pass. **AC:** `SPEC-003-AC-003`–`005`, `SPEC-003-AC-008`.
  - **On Failure:** Reconcile Pydantic and Zod schemas.

- [x] **T12.2: Add & Run Worker Unit Tests**
  - **Reqs:** `SPEC-003-FR-007`, `SPEC-003-NFR-007` | **Deps:** `T07.2` | **Parallel:** Yes (with `T12.1`)
  - **Files:** `apps/worker/src/tests/test_worker.py`
  - **Instructions:** Test `worker_status()`, `cli()`, and invalid `WorkerSettings` non-zero exit.
  - **Verify:** `uv run --locked pytest apps/worker`
  - **Expected:** `100%` pass. **AC:** `SPEC-003-AC-006`.
  - **On Failure:** Fix worker config or CLI exit code.

- [x] **T12.3: Execute 16-Point Python Packaging & Isolation Verification**
  - **Reqs:** `SPEC-003-FR-003`, `SPEC-003-FR-014` | **Deps:** `T12.1`, `T12.2` | **Parallel:** No
  - **Files:** `tests/test_python_isolation.py`
  - **Instructions:** Verify editable installs, wheel builds (`uv build --wheel`), wheel ZIP contents, clean separate-venv wheel installs, external `$env:TEMP` imports with empty `PYTHONPATH`, `__file__` module-origin assertions, `import src` rejection, and `uv run --locked lint-imports`.
  - **Verify:** `uv run --locked pytest tests/test_python_isolation.py` and `uv run --locked lint-imports`
  - **Expected:** Exit `0` for both, zero `src` collisions. **AC:** `SPEC-003-AC-007`, `SPEC-003-AC-016`.
  - **On Failure:** Document blocker or propose `SPEC-002` amendment for human approval.

- [x] **T12.4: Verify Turborepo Cache Invalidation (9 Targets)**
  - **Reqs:** `SPEC-003-FR-011` | **Deps:** `T11.1`, `T12.3` | **Parallel:** No
  - **Files:** None (verification run)
  - **Instructions:** Run controlled temporary edits (restoring each immediately) to verify cache misses on: (1) Python `src/**`, (2) Python `tests/**`, (3) root `pyproject.toml`, (4) member `pyproject.toml`, (5) `uv.lock`, (6) `packages/config-typescript`, (7) `packages/contracts`, (8) `NEXT_PUBLIC_API_URL`, and (9) `turbo.json` / toolchain config.
  - **Verify:** `pnpm test`
  - **Expected:** Cache miss observed on every tracked target; disable cache for any task where safety cannot be proven. **AC:** `SPEC-003-AC-017`.
  - **On Failure:** Fix `$TURBO_DEFAULT$` / `$TURBO_ROOT$` `inputs` or `env` in `turbo.json`, or set `"cache": false`.

## T13 — Lockfile Reconciliation, Reproducibility & Audits

- [x] **T13.1: Reconcile & Verify Lockfiles (`--frozen-lockfile`, `--locked --all-packages`)**
  - **Reqs:** `SPEC-003-FR-013` | **Deps:** `T12.4` | **Parallel:** No
  - **Files:** `pnpm-lock.yaml`, `uv.lock`
  - **Instructions:** Run `pnpm install --frozen-lockfile`, `uv lock --check`, and `uv sync --locked --all-packages` individually against final manifests.
  - **Verify:** Run each of the 3 commands individually.
  - **Expected:** All 3 exit `0`. **AC:** `SPEC-003-AC-001`, `SPEC-003-AC-002`.
  - **On Failure:** Re-run `pnpm install` / `uv lock` and re-verify frozen/locked parity.

- [x] **T13.2: Run Transitive Vulnerability & License Audits**
  - **Reqs:** `SPEC-003-NFR-006` | **Deps:** `T13.1` | **Parallel:** No
  - **Files:** `specs/003-monorepo-foundation/verification.md`
  - **Instructions:** Run `pnpm audit` and `uv run --locked pip-audit` individually, plus inspect resolved lockfile licenses against `LICENSE_REGISTER.md`.
  - **Verify:** Run `pnpm audit` and `uv run --locked pip-audit` separately.
  - **Expected:** `0` AGPL/GPL/SSPL packages, `0` unmitigated High/Critical CVEs. **AC:** `SPEC-003-AC-019`.
  - **On Failure:** Upgrade affected package or document exception before Phase G.

## T14 — Live Walking Skeleton & Final Build Gates

- [x] **T14.1: Execute 10-Step Live Walking Skeleton**
  - **Reqs:** `SPEC-003-FR-006`, `SPEC-003-FR-007`, `SPEC-003-FR-008`, `SPEC-003-FR-010` | **Deps:** `T13.1` | **Parallel:** No
  - **Files:** `specs/003-monorepo-foundation/verification.md`
  - **Instructions:** Execute all 10 steps in `acceptance-criteria.md` (`:8000` API, `:3000` Web, 30s readiness timeout, stop API, verify error UI, restart API, verify recovery, run worker smoke, clean up only test-owned PIDs).
  - **Verify:** Live execution + recorded evidence.
  - **Expected:** All 10 steps pass with real processes. **AC:** `SPEC-003-AC-003`, `SPEC-003-AC-011`.
  - **On Failure:** Debug CORS, env URL, or error boundary and re-run.

- [x] **T14.2: Run Final Production Build & Quality Suite**
  - **Reqs:** `SPEC-003-NFR-001`, `SPEC-003-NFR-003`, `SPEC-003-NFR-004` | **Deps:** `T14.1` | **Parallel:** No
  - **Files:** `specs/003-monorepo-foundation/verification.md`
  - **Instructions:** Run `pnpm lint`, `pnpm format:check`, `pnpm typecheck`, `pnpm test`, `pnpm build` individually.
  - **Verify:** Each command exits `0`.
  - **Expected:** `0` errors across all 5 gates. **AC:** `SPEC-003-AC-012`–`015`.
  - **On Failure:** Fix failing package and re-run.

## T15 — Documentation and Quality Gates

- [x] **T15.1: Verify Repository Completeness & Governance Validators**
  - **Reqs:** `SPEC-003-NFR-002`, `SPEC-003-NFR-005` | **Deps:** `T14.2` | **Parallel:** No
  - **Files:** `PROJECT_STATUS.md`, `CHANGELOG.md`, `specs/003-monorepo-foundation/verification.md`
  - **Instructions:** Run `verify_governance.py`, `verify_spec_001.py`, `verify_spec_002.py`, `verify_spec_003.py`, `verify_repo_completeness.py`, and all fixture suites individually.
  - **Verify:** Each validator exits `0`.
  - **Expected:** `0` broken links, `0` manual files `>= 1000` lines, `0` secrets. **AC:** `SPEC-003-AC-020`.
  - **On Failure:** Fix oversized files or broken links.

## T16 — Final Review and Git Integration Preparation

- [ ] **T16.1: Final Code & Constitution Review + Phase G Approval Request**
  - **Reqs:** All `SPEC-003-FR-*`, `SPEC-003-NFR-*`, `SPEC-003-AC-*` | **Deps:** `T15.1` | **Parallel:** No
  - **Files:** `PROJECT_STATUS.md`, `docs/releases/SPECIFICATION_REGISTER.md`
  - **Instructions:** Review full diff against `AGENTS.md` and `.github/PULL_REQUEST_TEMPLATE.md`, verify `git --no-pager diff --check`, and request explicit human approval before committing, pushing, or merging into `develop`.
  - **Verify:** `git status --short` and `git --no-pager diff --check`.
  - **Expected:** Clean diff, zero `SPEC-004`+ code, explicit human approval before Git integration. **AC:** `SPEC-003-AC-020`.
  - **On Failure:** Hold branch until human approves.
