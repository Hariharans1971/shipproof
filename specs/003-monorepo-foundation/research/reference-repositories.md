# Reference Repository Research (`SPEC-003` Phase A)

- **Research Date:** `2026-12-09`
- **Policy:** Inspect architectural patterns only; do not blindly clone or copy external repositories.

| Repository | URL | License | Patterns Evaluated | Applicable Takeaways for ShipProof | Limitations / Exclusions |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`vercel/turborepo`** | `https://github.com/vercel/turborepo` | MIT | `turbo.json` (`tasks`, `^build`, `outputs`, `persistent: true`), `pnpm-workspace.yaml`, `packages/ui`, `packages/typescript-config`, `packages/eslint-config` | Use `^build` dependency graph, exclude `.next/cache/**` from outputs, share tsconfig/eslint bases via `packages/config-*`. | JS-centric examples; Python `uv` tasks require explicit root/package scripts. |
| **`vercel/next.js`** | `https://github.com/vercel/next.js` | MIT | App Router `src/app/` structure, route groups, `next.config.ts` | Use `src/app/` layout with `transpilePackages` for `packages/ui` and `packages/contracts`. | Do not couple `apps/web` to backend Python runtime. |
| **`fastapi/full-stack-fastapi-template`** | `https://github.com/fastapi/full-stack-fastapi-template` | MIT | `uv` + `ruff` + `mypy` + `pytest` + OpenAPI client generation | Confirms `uv sync`, `uv run ruff check/format`, and OpenAPI-to-TS client generation workflow. | Uses `app/` + Vite + SQLModel; ShipProof uses `apps/api/src/domains/` + Next.js + SQLAlchemy 2.x (`SPEC-002`). |
| **`fastapi/fastapi`** | `https://github.com/fastapi/fastapi` | MIT | Router modularity, Pydantic v2 schemas, `lifespan`, OpenAPI 3.1 | Clean `/api/v1` router mounting and `TestClient` / `AsyncClient` testing. | None. |
| **`astral-sh/uv`** | `https://github.com/astral-sh/uv` | Apache-2.0 / MIT | `[tool.uv.workspace]`, `uv.lock`, `uv sync --frozen`, `uv run --package` | Single root `pyproject.toml` workspace + `uv.lock` shared across `apps/api` and `apps/worker`. | Requires compatible Python/dep ranges across all workspace members. |
| **`astral-sh/ruff`** | `https://github.com/astral-sh/ruff` | MIT | Single `[tool.ruff]` config in root `pyproject.toml` | Unified linting + formatting (`ruff check` + `ruff format --check`) replacing flake8/black/isort. | Does not replace `mypy` strict type checking. |
| **`shadcn-ui/ui`** | `https://github.com/shadcn-ui/ui` | MIT | `components.json` monorepo workspace config + Tailwind v4 `@theme` | Place shared components in `packages/ui` with `components.json` aliases. | Do not install full component catalog in `SPEC-003` (deferred to `SPEC-013`). |
| **`microsoft/playwright`** | `https://github.com/microsoft/playwright` | Apache-2.0 | Root/E2E test runner + `mcr.microsoft.com/playwright` Linux container | Keep root `tests/` ready for `SPEC-005`/`029` E2E; avoid heavy browser binary downloads in `SPEC-003` unless needed. | Browser binaries are large; defer E2E suite to `SPEC-005`/`029`. |
| **`pytest-dev/pytest`** | `https://github.com/pytest-dev/pytest` | MIT | `[tool.pytest.ini_options]` `testpaths`, `asyncio_mode` | Root `pyproject.toml` `pytest` discovery across `apps/api` and `apps/worker`. | `pytest-asyncio` needed for `async def` FastAPI endpoint tests. |
