# SPEC-003 Phase A.1: Recommended Toolchain Baseline

- **Date:** `2026-12-09`
- **Status:** Proposed Baseline (Pending Human Authorization; no installations/upgrades performed in Phase A.1)

---

## 1. Runtime & Toolchain Pinning Matrix

| Tool / Runtime | Supported Range | Local Observed | Recommended Dev Pin | Recommended CI Pin (`SPEC-005`) | Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Node.js** | `>=24.22.1 <25` (or `24 LTS`) | `24.22.1` | `24.22.1` | `24.x` (latest `24` LTS) | Installed locally; satisfies all `engines` (`>=20.9`, `^24.15`). |
| **pnpm** | `10.19.0` (or `12.x`) | `10.19.0` | `pnpm@10.19.0` | `pnpm@10.19.0` (via `packageManager`) | Installed & supported; exact `packageManager` pin ensures local/CI parity. |
| **Python** | `>=3.13,<3.14` | `3.13.1` | **`3.13.17`** (recommended patch) | **`3.13.18`** (or `3.13.17+`) | `3.13.1` lacks security fixes in `3.13.17`/`3.13.18` (SSL CA distrust, Expat 2.9.0, tarfile, Windows mimetypes). |
| **uv** | `>=0.12.4 <0.14` | `0.12.4` | `0.12.4` (optional `0.13.13`) | `0.12.4` (or `0.13.13`) | `0.12.4` supports `[tool.uv.workspace]` and `uv.lock`; retain unless `0.13.x` needed. |
| **Git** | `>=2.45` | `2.53.0.windows.1` | `2.53.0.windows.1` | Runner default | Compatible. |
| **PowerShell** | `>=5.1` | `5.1.26100.10068` | `5.1` (no `pwsh` req) | Linux `bash` (`ubuntu-latest`) | Portable Node/Python scripts avoid PS 5.1 `&&`/`||` issues. |

---

## 2. Exact Python Package Layout (`SPEC-002` Preserved)

Preserving `SPEC-002` canonical `apps/api/src/domains/` (`AUD-003`) without introducing a conflicting nested `src/shipproof_api/` directory:

```text
shipproof/
├── pyproject.toml                  # Root uv workspace: members = ["apps/api", "apps/worker"]
│                                   # Centralizes [tool.ruff], [tool.mypy], [tool.pytest.ini_options], [tool.importlinter]
├── uv.lock                         # Single root lockfile (generated in Phase C)
├── apps/
│   ├── api/
│   │   ├── pyproject.toml          # name = "shipproof-api", build-backend = "hatchling.build" (or uv_build)
│   │   ├── package.json            # Thin Turbo wrapper: lint, typecheck, test, format:check, dev
│   │   └── src/
│   │       ├── __init__.py
│   │       ├── main.py             # FastAPI app factory create_app() + app = create_app()
│   │       ├── core/
│   │       │   ├── config.py       # pydantic-settings BaseSettings
│   │       │   ├── errors.py       # Standard error envelope
│   │       │   └── logging.py      # structlog JSON config
│   │       ├── adapters/           # Placeholder for SPEC-010/015/020
│   │       ├── domains/
│   │       │   └── health/
│   │       │       ├── router.py   # GET /api/v1/health
│   │       │       ├── schemas.py  # HealthResponse
│   │       │       └── tests/test_health.py
│   │       └── tests/test_app.py
│   └── worker/
│       ├── pyproject.toml          # name = "shipproof-worker"
│       ├── package.json            # Thin Turbo wrapper: lint, typecheck, test, format:check
│       └── src/
│           ├── __init__.py
│           ├── main.py             # Smoke entry point worker_status()
│           ├── config.py           # WorkerSettings (pydantic-settings)
│           └── tests/test_worker.py
```

- **How Imports Work:**
  - **Development / Tests / Editable Install:** `apps/api/pyproject.toml` sets `pythonpath = ["src"]` (for `pytest`) and `hatchling` / `setuptools` maps `src` or `uv run --directory apps/api uvicorn src.main:app` / `main:app` with `PYTHONPATH=src`.
  - **Packaged Execution:** Wheel builds package `core`, `adapters`, `domains`, `main.py` via `[tool.hatch.build.targets.wheel] packages = ["src/core", "src/adapters", "src/domains", "src/main.py"]` (or explicit namespace mapping) — **verified in Phase C** without altering `apps/api/src/domains/`.
  - **Import Boundaries:** Enforced by `[tool.importlinter]` (`router -> service -> repository -> models`; no cross-domain `repository`/`models` imports).

---

## 3. Turborepo + `uv` Integration Strategy

- **Discovery:** `pnpm-workspace.yaml` includes `apps/*` and `packages/*`. `apps/api/package.json` and `apps/worker/package.json` are private, dependency-free thin wrappers exposing `lint`, `typecheck`, `test`, `format:check`, and `dev` (API only).
- **Commands:** Use `uv run --frozen ...` (after initial `uv sync --frozen`) with `node` or `python` scripts — zero `&&` or `||` shell chaining so Windows PowerShell 5.1 and Linux `sh` behave identically.
- **Cache Inputs & Outputs:** `turbo.json` tracks `uv.lock`, `pyproject.toml`, and `src/**` as task inputs; `dev` sets `"cache": false, "persistent": true`.
