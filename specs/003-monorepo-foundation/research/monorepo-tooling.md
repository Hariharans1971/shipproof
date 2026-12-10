# Monorepo Tooling Architecture (`pnpm` + `Turborepo` + `uv`)

- **References:** `SPEC-002` [monorepo-architecture.md](../../002-system-architecture/architecture/monorepo-architecture.md), `ADR-001`.

## 1. Workspace Configuration

- **`pnpm-workspace.yaml`:**
  ```yaml
  packages:
    - "apps/*"
    - "packages/*"
  ```
- **Root `package.json`:**
  - `"private": true`, `"packageManager": "pnpm@10.19.0"` (or updated exact version), `"engines": { "node": ">=24.22.1 <27" }`.
  - Root scripts delegate to `turbo`: `build`, `lint`, `typecheck`, `test`, `format:check`, `dev`.
- **Root `pyproject.toml` (`[tool.uv.workspace]`):**
  - `members = ["apps/api", "apps/worker"]` (plus future shared Python packages if needed).

## 2. Turborepo Task Graph (`turbo.json`)

| Task | `dependsOn` | `outputs` | `cache` | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `build` | `["^build"]` | `[".next/**", "!.next/cache/**", "dist/**"]` | `true` | Builds `packages/*` before `apps/web`. |
| `lint` | `["^lint"]` | `[]` | `true` | Runs `eslint` (JS/TS) and `uv run ruff check` (Python). |
| `typecheck` | `["^build"]` | `["tsconfig.tsbuildinfo"]` | `true` | Runs `tsc --noEmit` (JS/TS) and `uv run mypy` (Python). |
| `test` | `["^build"]` | `["coverage/**"]` | `true` | Runs `vitest run` (JS/TS) and `uv run pytest` (Python). |
| `format:check` | `[]` | `[]` | `true` | Runs `prettier --check` and `uv run ruff format --check`. |
| `dev` | `[]` | `[]` | `false` (`persistent: true`) | Orchestrates local dev servers (`apps/web`, `apps/api`). |

## 3. Cache & Output Boundaries

- `.turbo/`, `.next/`, `dist/`, `coverage/`, `.venv/`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/` are already excluded in root `.gitignore`.
- `infra/`, `docs/`, `specs/`, `scripts/`, `tests/` are not workspace packages; `globalDependencies` in `turbo.json` should avoid invalidating caches on unrelated `docs/` edits while tracking root `.env.example` and lockfiles.
