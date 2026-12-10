# SPEC-003 Phase C: Python Packaging & Isolation Audit (`FIND-003-02`)

- **Preserved Physical Paths:** `apps/api/src/domains/`, `apps/api/src/core/`, `apps/worker/src/` (`SPEC-002` `AUD-003`).
- **Build Backend:** `hatchling` (`requires = ["hatchling"]`, `build-backend = "hatchling.build"`).

## 1. Exact Proposed `pyproject.toml` Configuration
- **`apps/api/pyproject.toml`:**
  ```toml
  [build-system]
  requires = ["hatchling"]
  build-backend = "hatchling.build"

  [project]
  name = "shipproof-api"
  version = "0.1.0"
  requires-python = ">=3.13,<3.14"

  [tool.hatch.build.targets.wheel]
  packages = ["src"]

  [tool.hatch.build.targets.wheel.sources]
  "src" = "shipproof_api"
  ```
- **`apps/worker/pyproject.toml`:** Identical `hatchling` pattern with `name = "shipproof-worker"`, `"src" = "shipproof_worker"`, and `[project.scripts] shipproof-worker-smoke = "shipproof_worker.main:cli"`.

## 2. Mandatory 16-Point Phase E/F Verification Checklist
1. `shipproof-api` editable install (`uv sync --locked`).
2. `shipproof-worker` editable install (`uv sync --locked`).
3. Both installed simultaneously in the single root `uv` workspace `.venv`.
4. `apps/api` wheel build (`uv build --package shipproof-api --wheel`).
5. `apps/worker` wheel build (`uv build --package shipproof-worker --wheel`).
6. ZIP inspection of both `.whl` files confirming `shipproof_api/...` and `shipproof_worker/...` (no top-level `src/`).
7. Both `.whl` files installed together into a **separate clean virtual environment**.
8. Imports executed from **outside the repository** (`$env:TEMP`).
9. **Empty `PYTHONPATH`** (`$env:PYTHONPATH = ""`).
10. Assert `__file__` module origins resolve to `.venv` / `shipproof_api` & `shipproof_worker` (not `cwd`).
11. Assert `import src` raises `ModuleNotFoundError` (no ambiguous top-level `src`).
12. `apps/api` ASGI entry point `shipproof_api.main:app` boots.
13. `apps/worker` console entry point `shipproof-worker-smoke` executes.
14. `pytest` collects both suites without duplicate module names.
15. `mypy --strict` resolves `shipproof_api` and `shipproof_worker` cleanly.
16. `uv run --locked lint-imports` enforces `[tool.importlinter]` contracts.

## 3. Fallback Alternative (If Editable `sources` Fails)
If Hatchling editable mode does not expose `shipproof_api` / `shipproof_worker` cleanly without `src` collision during Phase E testing, do **not** silently alter `SPEC-002`: propose a formal `SPEC-002` amendment to nest `apps/api/src/shipproof_api/` and `apps/worker/src/shipproof_worker/` and request explicit human approval.
