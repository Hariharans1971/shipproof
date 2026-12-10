# Testing & Quality Strategy (`SPEC-003`)

- **References:** `SPEC-002` [testing-architecture.md](../../002-system-architecture/architecture/testing-architecture.md), [ci-quality-architecture.md](../../002-system-architecture/architecture/ci-quality-architecture.md).

## 1. `SPEC-003` Verification Gates

| Layer | Tool | Target Check | Planned CI Gate (`SPEC-005`) |
| :--- | :--- | :--- | :--- |
| **JS/TS Lint** | `eslint` | `packages/config-eslint` rules across `apps/web`, `packages/*` | `pnpm lint` |
| **JS/TS Format** | `prettier` | `prettier --check .` | `pnpm format:check` |
| **JS/TS Types** | `typescript` (`tsc`) | `tsc --noEmit` with `strict: true` | `pnpm typecheck` |
| **JS/TS Unit** | `vitest` + `@testing-library/react` | `packages/contracts`, `packages/api-client`, `packages/ui`, `apps/web` | `pnpm test` |
| **Frontend Build** | `next build` | Production App Router build (`apps/web`) | `pnpm build` |
| **Python Lint & Format** | `ruff` | `ruff check .` and `ruff format --check .` | `uv run ruff ...` |
| **Python Types** | `mypy` | `mypy` strict mode across `apps/api`, `apps/worker` | `uv run mypy ...` |
| **Python Boundaries** | `import-linter` | Enforce `router -> service -> repository -> models` & no cross-domain repo imports | `uv run lint-imports` (`SPEC-005`) |
| **Python Unit & Smoke** | `pytest` + `pytest-asyncio` + `httpx` | `/api/v1/health`, config validation, `apps/worker` import/smoke | `uv run pytest` |
| **Governance & Completeness** | `scripts/verify_*.py` | `verify_governance.py` (`<= 999` lines, 0 broken links, 0 secrets), `verify_repo_completeness.py` | Required in `SPEC-005` |

## 2. Deterministic Test Rules

- Zero network calls, zero live DB, zero live Valkey/S3, zero paid LLM calls in `SPEC-003` tests.
- All unit/smoke tests must pass offline in both Windows PowerShell and Linux CI.
