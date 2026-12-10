# Contract: Turborepo Task Runner & Python Wrappers

- **Owner:** Root `package.json`, `turbo.json`, `apps/api/package.json`, `apps/worker/package.json`
- **Requirements:** `SPEC-003-FR-011`, `SPEC-003-NFR-001`

| Root Script | Turbo Task | JS/TS Targets | Python Targets (`uv run --locked`) | Cache |
| :--- | :--- | :--- | :--- | :---: |
| `pnpm dev` | `dev` | `apps/web` (`next dev`) | `apps/api` (`uvicorn shipproof_api.main:app --reload`) | `false` (`persistent: true`) |
| `pnpm build` | `build` | `packages/*`, `apps/web` (`next build`) | `uv lock --check` | `true` |
| `pnpm lint` | `lint` | `eslint` across `apps/web`, `packages/*` | `ruff check` + `lint-imports` | `true` |
| `pnpm format:check` | `format:check` | `prettier --check` | `ruff format --check` | `true` |
| `pnpm typecheck` | `typecheck` | `tsc --noEmit` | `mypy --strict` | `true` |
| `pnpm test` | `test` | `vitest run` | `pytest` | `true` |

## Cross-Platform & Cache Rules
- Zero `&&`, `||`, `rm -rf`, `export`, or semicolon-chained multi-gate commands in `package.json` / `turbo.json` (Windows PowerShell `5.1` compatible).
- Python task `inputs` in `turbo.json` MUST use `$TURBO_DEFAULT$`, `$TURBO_ROOT$/pyproject.toml`, `$TURBO_ROOT$/uv.lock`, `pyproject.toml`, `src/**`, `tests/**` so Python edits never hit stale Turbo caches.
