# SPEC-003: Monorepo Foundation — Formal Specification

- **Specification ID:** `SPEC-003`
- **Status:** `Phase E/F Complete (Pending Manual Browser Check & Phase G Approval)`
- **Branch:** `chore/003-monorepo-foundation` (base `f700812` on `develop`)
- **Target Release:** `v0.1.0` (unreleased)
- **Dependencies:** `SPEC-002` (`Merged` at `f700812`, PR #6)
- **Governing Standards:** [Constitution](../../.specify/memory/constitution.md), [AGENTS.md](../../AGENTS.md), [SPEC-002 Architecture Baseline](../002-system-architecture/audit/architecture-baseline.md)

---

## 1. Problem Statement & Objectives

### Problem Statement
ShipProof has ratified its product specification (`SPEC-001`) and system architecture (`SPEC-002`), but the repository currently contains only governance, specifications, and validator scripts. There is no buildable JavaScript/TypeScript or Python workspace, no shared contract or UI package boundary, and no runnable walking skeleton to support downstream infrastructure (`SPEC-004`), CI (`SPEC-005`), database (`SPEC-006`), or feature modules (`SPEC-007`–`SPEC-069`).

### Objectives
1. Establish the canonical `pnpm` + `Turborepo` + `uv` monorepo layout (`apps/web`, `apps/api`, `apps/worker`, `packages/*`).
2. Enforce strict package boundaries, Python package isolation (`apps/api/src/domains/`), and cross-platform Windows PowerShell 5.1 / Linux execution.
3. Deliver a deterministic, minimal walking skeleton proving end-to-end health connectivity, type safety, linting, formatting, unit testing, and production build without premature downstream infrastructure.

---

## 2. Scope, Non-Goals & Explicit Downstream Exclusions

### In Scope (`SPEC-003`)
- Root monorepo configuration (`package.json`, `pnpm-workspace.yaml`, `turbo.json`, root `pyproject.toml`, `.nvmrc`/`.node-version`, `.python-version`, `.env.example`, `.prettierrc`, `.prettierignore`).
- `apps/web`: Minimal Next.js App Router shell with Foundation Status page, health connectivity check, Tailwind v4, and unit tests.
- `apps/api`: Minimal FastAPI modular monolith (`apps/api/src/{main.py,core/,adapters/,domains/health/}`) with `/api/v1/health`, OpenAPI 3.1, Pydantic settings, Structlog JSON logging, correlation ID, and standard error envelope.
- `apps/worker`: Separately importable Python worker package (`apps/worker/src/`) with validated settings and deterministic smoke entrypoint (`worker_status()`).
- `packages/config-typescript`, `packages/config-eslint`, `packages/contracts`, `packages/api-client`, `packages/ui`.
- Reproducible lockfiles (`pnpm-lock.yaml`, `uv.lock`) generated in Phase E, plus unit/smoke/build verification in Phase F.

### Non-Goals & Explicit Downstream Exclusions
| Excluded Capability | Target Spec |
| :--- | :--- |
| Docker Compose, PostgreSQL, Valkey, SeaweedFS containers | `SPEC-004` |
| GitHub Actions CI workflows, `pip-audit`/`pnpm audit` CI gates | `SPEC-005` |
| SQLAlchemy, Alembic migrations, `psycopg`, `platform` schema | `SPEC-006` |
| `tenant_<id>` schema-per-tenant isolation | `SPEC-007` |
| Clerk authentication, JWKS verification | `SPEC-008` |
| Server-side 11-role RBAC (`policies.py`) | `SPEC-009` |
| Private S3 object storage (`boto3`) | `SPEC-010` |
| Full design system, 13 public + 22 app pages, `@xyflow/react` | `SPEC-013`, `SPEC-014`, `SPEC-018` |
| Celery queues, Valkey broker, GitHub App, AI Gateway | `SPEC-015`, `SPEC-016`, `SPEC-020` |

---

## 3. Developer Personas & Prioritized Stories

- **`DEV-P1` (Full-Stack Engineer, Windows/Linux):** Needs `pnpm install --frozen-lockfile`, `uv sync --frozen`, `pnpm dev`, `pnpm lint`, `pnpm typecheck`, `pnpm test`, and `pnpm build` to work identically on Windows PowerShell 5.1 and Linux.
- **`DEV-P2` (Backend/Python Engineer):** Needs `apps/api/src/domains/` and `apps/worker/src/` cleanly isolated in a single `uv` workspace with zero `PYTHONPATH` hacks or `src` namespace collisions.
- **`DEV-P3` (Frontend Engineer):** Needs shared `@shipproof/ui`, `@shipproof/contracts`, `@shipproof/api-client`, and strict `@shipproof/config-*` presets ready for `SPEC-013`.

| Story ID | Priority | Story |
| :--- | :---: | :--- |
| `SPEC-003-US-01` | P0 | As `DEV-P1`, I can run root workspace commands via Turborepo without POSIX-only shell failures on Windows PS 5.1. |
| `SPEC-003-US-02` | P0 | As `DEV-P2`, I can boot `apps/api` (`GET /api/v1/health`) and run `apps/worker` smoke checks in an isolated `uv` workspace. |
| `SPEC-003-US-03` | P0 | As `DEV-P3`, I can boot `apps/web` and see live backend health status validated by `@shipproof/contracts` and `@shipproof/api-client`. |
| `SPEC-003-US-04` | P1 | As `DEV-P1`, I can run `lint`, `format:check`, `typecheck`, `test`, and `build` with deterministic caching and zero stale Python passes. |

---

## 4. Functional Requirements (`SPEC-003-FR-001` – `SPEC-003-FR-014`)

| ID | Title | Requirement | Source Trace |
| :--- | :--- | :--- | :--- |
| `SPEC-003-FR-001` | Root Workspace Configuration | Provide root `package.json` (`packageManager: pnpm@10.19.0`), `pnpm-workspace.yaml` (`apps/*`, `packages/*`), `turbo.json`, `.nvmrc`/`.python-version`, and `.env.example`. | `SPEC-002-AR-001`, `ADR-001` |
| `SPEC-003-FR-002` | Shared TS & ESLint Configs | Provide `@shipproof/config-typescript` (`base.json`, `nextjs.json`, `react-library.json` with `strict: true`) and `@shipproof/config-eslint` flat configs (`base.mjs`, `nextjs.mjs`, `react-internal.mjs`). | `SPEC-002-AR-001`, Const. #7 |
| `SPEC-003-FR-003` | Python `uv` Workspace & Isolation | Provide root `pyproject.toml` (`[tool.uv.workspace]` for `apps/api`, `apps/worker`) with unique package identities (`shipproof-api`, `shipproof-worker`), preserving `apps/api/src/domains/` and `apps/worker/src/` without `src` import collisions. | `SPEC-002-AR-001`, `AUD-003` |
| `SPEC-003-FR-004` | Shared Contracts (`@shipproof/contracts`) | Define `HealthResponseSchema`, `ErrorEnvelopeSchema`, and shared status enums using `zod` with zero runtime side effects. | `SPEC-002-AR-011`, Const. #13 |
| `SPEC-003-FR-005` | FastAPI Application Foundation | Provide `apps/api/src/main.py` (`create_app()`), lifespan hooks, `pydantic-settings` config, `structlog` JSON logging, `X-Correlation-ID` propagation, standard error envelope, and explicit dev CORS. | `SPEC-002-AR-011`, `SPEC-002-AR-019` |
| `SPEC-003-FR-006` | Health Domain & Endpoint | Provide `apps/api/src/domains/health/` exposing `GET /api/v1/health` returning actual foundation state (`status`, `service`, `version`, `environment`) without falsely reporting DB/S3/queue readiness. | `SPEC-002-AR-001`, `SPEC-002-AR-011` |
| `SPEC-003-FR-007` | Worker Foundation (`apps/worker`) | Provide `apps/worker/src/` with `WorkerSettings` (`pydantic-settings`), deterministic `worker_status()` smoke entrypoint, structured output, and zero Celery/Valkey runtime dependency. | `SPEC-002-AR-010`, `DEC-06` |
| `SPEC-003-FR-008` | Shared API Client (`@shipproof/api-client`) | Provide typed `fetch` client (`getHealth`) with runtime Zod validation, `AbortController` timeout, and typed error handling for unavailable/invalid responses. | `SPEC-002-AR-011`, `SPEC-002-AR-012` |
| `SPEC-003-FR-009` | Shared UI Primitives (`@shipproof/ui`) | Provide `cn()` utility, Tailwind v4 `@theme` base CSS, and minimal accessible primitives (`Button`, `StatusBadge`) without full `SPEC-013` design system bloat. | `SPEC-002-AR-012`, `SPEC-001-NFR-005` |
| `SPEC-003-FR-010` | Next.js App Router Shell (`apps/web`) | Provide `src/app/layout.tsx`, `globals.css`, `page.tsx` (Foundation Status page), `error.tsx`, Zod-validated `NEXT_PUBLIC_API_URL`, and `loading`/`success`/`error` connectivity states. | `SPEC-002-AR-012`, `SPEC-002-AR-014` |
| `SPEC-003-FR-011` | Turborepo Task Orchestration | Orchestrate `dev`, `build`, `lint`, `typecheck`, `test`, and `format:check` across JS/TS and wrapped Python `uv run --frozen` tasks with accurate lockfile/config/source inputs. | `SPEC-002-AR-001`, `SPEC-002-AR-024` |
| `SPEC-003-FR-012` | OpenAPI & Contract Parity | Export FastAPI OpenAPI 3.1 schema and verify parity between `HealthResponse` / `ErrorEnvelope` Python models and `@shipproof/contracts` Zod schemas. | `SPEC-002-AR-011`, Const. #13 |
| `SPEC-003-FR-013` | Reproducible Lockfiles | Generate and verify `pnpm-lock.yaml` (`pnpm install --frozen-lockfile`) and `uv.lock` (`uv sync --frozen`) in Phase E/F. | Const. #23 |
| `SPEC-003-FR-014` | Import Boundary Enforcement | Configure `[tool.importlinter]` contracts in root `pyproject.toml` enforcing `router -> service -> repository -> models` and forbidding cross-domain repository/model imports. | `SPEC-002-AR-002` |

---

## 5. Non-Functional Requirements (`SPEC-003-NFR-001` – `SPEC-003-NFR-008`)

| ID | Title | Requirement | Source Trace |
| :--- | :--- | :--- | :--- |
| `SPEC-003-NFR-001` | Cross-Platform Compatibility | All workspace scripts and tasks must execute cleanly on Windows PowerShell `5.1` and Linux (`ubuntu-latest`) without `&&`/`||` or bash-only commands. | `SPEC-002-AR-024` |
| `SPEC-003-NFR-002` | File-Size Ceiling | Every manually maintained source file must remain `<= 999` lines (target `100`–`400`). | Const. #6 |
| `SPEC-003-NFR-003` | Strict Static Typing | Zero `tsc --noEmit` errors and zero `mypy --strict` errors across all `SPEC-003` packages and apps. | Const. #7 |
| `SPEC-003-NFR-004` | Lint & Format Determinism | Zero `eslint`, `prettier --check`, `ruff check`, and `ruff format --check` violations. | `SPEC-002-AR-024` |
| `SPEC-003-NFR-005` | Secret & Env Safety | Zero committed secrets; all runtime env vars documented in `.env.example` and validated at startup. | Const. #16, #23 |
| `SPEC-003-NFR-006` | License Compliance | Zero `AGPL`, `GPL`, or `SSPL` dependencies in `SPEC-003` direct or resolved lockfiles. | Const. #24 |
| `SPEC-003-NFR-007` | Deterministic Offline Tests | All `SPEC-003` unit/component/smoke tests must pass deterministically offline without live DB, Valkey, S3, or external APIs. | Const. #18, #19 |
| `SPEC-003-NFR-008` | Basic Accessibility | Foundation UI in `apps/web` and `packages/ui` must use semantic HTML, `aria-busy` on loading, and keyboard-accessible controls. | Const. #20, `SPEC-001-NFR-005` |

---

## 6. Assumptions, Constraints, Edge Cases & Failure Scenarios

- **Assumptions:** Local `Node 24.22.1`, `pnpm 10.19.0`, `uv 0.12.4`, and `Python 3.13` (`3.13.17+` patch recommended) are available; `npm`/`PyPI` network access is available during Phase E lockfile generation.
- **Constraints:** Preserve `SPEC-001` (`35` modules, `122` FRs, `16` NFRs, `145` ACs) and `SPEC-002` (`98` docs, `14` ratified decisions, `apps/api/src/domains/`).
- **Edge Cases & Failure Scenarios:**
  - Invalid/missing `NEXT_PUBLIC_API_URL` or `API_PORT` -> fail fast with structured Zod / Pydantic validation error.
  - Backend stopped or unreachable -> `apps/web` displays explicit error state with retry action (no crash).
  - Request timeout or malformed JSON from `/api/v1/health` -> `@shipproof/api-client` aborts cleanly and returns typed validation/network error.
  - Stale Turborepo cache on Python edits -> prevented via explicit `inputs` (`pyproject.toml`, `uv.lock`, `src/**`, `tests/**`).
  - `src` top-level Python package collision -> prevented via explicit wheel/editable package isolation and out-of-directory import tests.
