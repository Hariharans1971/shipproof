# Development Workflow (`SPEC-003` Target State)

## 1. Reproducible Setup (Post-`SPEC-003` Implementation)

1. **JS/TS dependencies:** `pnpm install --frozen-lockfile` (using `pnpm-lock.yaml`).
2. **Python workspace:** `uv sync --frozen` (using root `uv.lock` into `.venv/`).
3. **Environment templates:** Copy `.env.example` -> `.env` (and `apps/web/.env.example` -> `apps/web/.env.local` if used), never committing `.env`.

## 2. Standard Developer Commands

| Action | Command | Scope |
| :--- | :--- | :--- |
| **Start dev servers** | `pnpm dev` (via `turbo dev`) | `apps/web` (`:3000`) + `apps/api` (`:8000`) |
| **Build all** | `pnpm build` (`turbo build`) | `packages/*` + `apps/web` |
| **Lint all** | `pnpm lint` (`turbo lint`) | ESLint (JS/TS) + Ruff check (Python) |
| **Format check** | `pnpm format:check` | Prettier `--check` + Ruff `format --check` |
| **Typecheck all** | `pnpm typecheck` (`turbo typecheck`) | `tsc --noEmit` + `mypy --strict` |
| **Test all** | `pnpm test` (`turbo test`) | Vitest (JS/TS) + Pytest (Python) |
| **Governance checks** | `python scripts/verify_governance.py` | Docs, links, line ceilings, secrets |

## 3. Environment Configuration Strategy

- Root `.env.example` documents safe non-secret defaults (`APP_ENV=development`, `API_PORT=8000`, `NEXT_PUBLIC_API_URL=http://localhost:8000`, `CORS_ORIGINS=["http://localhost:3000"]`).
- `apps/api` validates env via `pydantic-settings` (`BaseSettings`) and fails fast on invalid types.
- `apps/web` validates public env via Zod (`src/lib/env.ts`).
