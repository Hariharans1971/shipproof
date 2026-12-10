# Python Workspace Organization (`uv` Workspace)

- **References:** `astral-sh/uv` workspace docs, `SPEC-002` [monorepo-architecture.md](../../002-system-architecture/architecture/monorepo-architecture.md).

## 1. Root `pyproject.toml` + `uv.lock`

- **Single Workspace Root:** Root `pyproject.toml` defines:
  ```toml
  [tool.uv.workspace]
  members = ["apps/api", "apps/worker"]
  ```
- **Shared Lockfile & `.venv`:** `uv lock` generates a single root `uv.lock` and `uv sync` populates a single root `.venv/` (gitignored).
- **Shared Tooling Config:** Root `pyproject.toml` centralizes `[tool.ruff]`, `[tool.mypy]`, `[tool.pytest.ini_options]`, and `[tool.importlinter]` so `apps/api` and `apps/worker` share identical lint, format, and type-check standards.

## 2. Member Packages (`apps/api` and `apps/worker`)

- **`apps/api/pyproject.toml` (`shipproof-api`):** Depends on `fastapi`, `uvicorn[standard]`, `pydantic`, `pydantic-settings`, `structlog`.
- **`apps/worker/pyproject.toml` (`shipproof-worker`):** Depends on `pydantic`, `pydantic-settings`, `structlog` (and optionally `shipproof-api = { workspace = true }` if sharing core schemas/contracts, or a future `packages/py-contracts` if decoupling).
- **Docker Build Compatibility (`SPEC-004`):** Building from repository root context allows `Dockerfile`s in `infra/docker/` to copy root `pyproject.toml`, `uv.lock`, `apps/api/`, and `apps/worker/` cleanly with `uv sync --frozen --no-dev`.
- **Turborepo Integration:** Root `package.json` or thin `package.json` manifests in `apps/api` and `apps/worker` (with `"private": true` and `uv run` scripts) allow `turbo lint`, `turbo typecheck`, and `turbo test` to orchestrate Python alongside JS/TS.
