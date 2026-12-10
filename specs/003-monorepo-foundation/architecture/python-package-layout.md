# Architecture: Python Package Isolation (`apps/api` & `apps/worker`)

- **Requirement:** `SPEC-003-FR-003`, `SPEC-003-FR-014`
- **Preserved Physical Paths:** `apps/api/src/domains/`, `apps/api/src/core/`, `apps/worker/src/` (`SPEC-002` `AUD-003`).

## 1. Resolving Top-Level `src` Collisions

Both `apps/api` and `apps/worker` store code under `src/`. Installing both directly as top-level `src` packages in the shared root `.venv` would collide.

- **Build Backend:** `hatchling` (`requires = ["hatchling>=1.33.0,<2.0"]`, `build-backend = "hatchling.build"`).
- **Workspace Synchronization:** `T05.2` runs `uv sync --locked --all-packages --no-install-workspace` (deps only); `T07.2` and `T13.1` run `uv sync --locked --all-packages` so both `shipproof-api` and `shipproof-worker` are explicitly installed.
- **Unique Distribution & Import Identities:**
  - `apps/api/pyproject.toml`: `name = "shipproof-api"`, `[tool.hatch.build.targets.wheel]` `packages = ["src"]`, `[tool.hatch.build.targets.wheel.sources]` `"src" = "shipproof_api"`.
  - `apps/worker/pyproject.toml`: `name = "shipproof-worker"`, `[tool.hatch.build.targets.wheel]` `packages = ["src"]`, `[tool.hatch.build.targets.wheel.sources]` `"src" = "shipproof_worker"`.
- **Exact Import Paths:**
  - API: `shipproof_api.main:app`, `shipproof_api.core.config`, `shipproof_api.domains.health.router`
  - Worker: `shipproof_worker.main:worker_status`, `shipproof_worker.main:cli`, `shipproof_worker.config:WorkerSettings`
- **Entry Points:**
  - API ASGI: `uvicorn shipproof_api.main:app`
  - Worker CLI: `[project.scripts] shipproof-worker-smoke = "shipproof_worker.main:cli"`
- **Root `uv` Workspace:** Root `pyproject.toml` sets `[tool.uv.workspace] members = ["apps/api", "apps/worker"]`.
- **Clean-Environment Verification:** Phase F tests must import both `shipproof_api` and `shipproof_worker` in the same `.venv` from an **external** working directory (e.g., system temp dir) with empty `PYTHONPATH` to prove zero `cwd`/`PYTHONPATH` leakage.
- **Import-Linter Contracts:** Root `pyproject.toml` `[tool.importlinter]` defines `root_package = "shipproof_api"` layer contracts (`domains.*.router -> domains.*.service -> domains.*.repository -> domains.*.models`) and forbids cross-domain `repository`/`models` imports.
