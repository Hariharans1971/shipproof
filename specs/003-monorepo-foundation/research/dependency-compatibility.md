# Dependency Compatibility Matrix (`SPEC-003` Candidate Dependencies)

> **Status:** Proposed compatibility matrix. Exact lockfile resolution (`pnpm-lock.yaml`, `uv.lock`) is deferred until Phase C/Implementation authorization.

| Package | Proposed Candidate | Runtime Req | Compatible Peers / Related Deps | License | Class | Owner | Evidence | Validation Still Required |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `turbo` | `^2.11.0` | Node `>=20` | `pnpm@10.19.0` | MIT | Required | Root | `DV` | `turbo build/lint/test` dry run |
| `next` | `^16.5.1` | Node `>=22` | `react@^19.3.1`, `react-dom@^19.3.1` | MIT | Required | `apps/web` | `DC` | `next build` + RSC smoke |
| `react` / `react-dom` | `^19.3.1` | Node `>=22` | `@testing-library/react@^16.3.3` | MIT | Required | `apps/web`, `packages/ui` | `DC` | Vitest React 19 render |
| `typescript` | `~6.0.3` (fallback `^5.8.0`) | Node `>=16.20` | `eslint-config-next@16.5.1`, `typescript-eslint@8.75.0` (`<6.1.0`) | Apache-2.0 | Required | `packages/config-typescript` | `DV` | `tsc --noEmit` runtime check |
| `tailwindcss` | `^4.3.5` | Node `>=20` | `@tailwindcss/postcss@^4.3.5` | MIT | Required | `apps/web`, `packages/ui` | `DC` | CSS `@theme` build in `next build` |
| `lucide-react` | `^1.89.0` | React `18/19` | `react@^19.3.1` | ISC | Required | `packages/ui` | `DC` | Tree-shaking + SSR check |
| `zod` | `^4.6.7` | TS `5+` | `packages/contracts`, `packages/api-client` | MIT | Required | `packages/contracts`, `packages/api-client` | `DC` | Verify `zod` v4 API in contract schemas |
| `eslint` | `^10.16.0` | Node `>=20` | `eslint-config-next` | MIT | Required | `packages/config-eslint` | `UA` | Verify `eslint-config-next` peer compat with ESLint 10 vs 9 |
| `prettier` | `^3.10.2` | Node `>=18` | `eslint-config-prettier` | MIT | Required | Root | `DC` | `prettier --check` |
| `vitest` | `^5.1.2` | Node `>=22` | `@testing-library/react@^16.3.3`, `jsdom` | MIT | Required | `apps/web`, `packages/*` | `DC` | `vitest run` |
| `fastapi` | `>=0.166.0,<0.167` | Python `3.13` | `pydantic>=2.14.3`, `uvicorn>=0.55.0` | MIT | Required | `apps/api` | `DC` | `uv lock` + `/api/v1/health` |
| `uvicorn[standard]` | `>=0.56.0,<0.57` | Python `3.13` | `fastapi>=0.166.0` | BSD-3-Clause | Required | `apps/api` | `DV` | Windows & Linux ASGI startup |
| `pydantic` | `>=2.14.4,<3.0` | Python `3.13` | `pydantic-settings>=2.16.4` | MIT | Required | `apps/api`, `apps/worker` | `DV` | Schema & OpenAPI 3.1 export |
| `pydantic-settings` | `>=2.16.4,<3.0` | Python `3.13` | `pydantic>=2.14.3` | MIT | Required | `apps/api`, `apps/worker` | `DC` | `.env` / env var validation |
| `httpx` | `>=0.29.0,<0.30` | Python `3.13` | `fastapi` (`TestClient`) | BSD-3-Clause | Required | `apps/api` (dev/test) | `DC` | FastAPI `TestClient` / `AsyncClient` |
| `structlog` | `>=26.1.0,<27.0` | Python `3.13` | None | MIT / Apache-2.0 | Required | `apps/api`, `apps/worker` | `DC` | JSON log output test |
| `pytest` | `>=9.2.0,<10.0` | Python `3.13` | `pytest-asyncio>=1.5.0` | MIT | Required | Root `uv` dev | `DC` | `uv run pytest` |
| `ruff` | `>=0.17.6,<0.18` | Win/Linux | None | MIT | Required | Root `uv` dev | `DC` | `ruff check` & `ruff format --check` |
| `mypy` | `>=2.4.1,<3.0` | Python `3.13` | `pydantic.mypy` plugin | MIT | Required | Root `uv` dev | `DC` | `mypy --strict` |
| `import-linter` | `>=2.17,<3.0` | Python `3.13` | None | BSD-2-Clause | Optional (`SPEC-003`) / Req (`SPEC-005`) | Root `uv` dev | `DC` | `lint-imports` contract check |
