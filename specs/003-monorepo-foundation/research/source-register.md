# Official Research Source Register (`SPEC-003` Phase A)

- **Research Date:** `2026-12-09`
- **Verification Method:** Web search against official documentation, npmjs.com, PyPI / pypistats / deps.dev, and official GitHub repositories.
- **Evidence Legend:** `DV` = Directly Verified (local CLI or registry search); `DC` = Documented Compatibility; `IC` = Inferred Compatibility; `UA` = Untested Assumption.

| Technology | Official Docs / Homepage | Registry / Repo URL | Verified Version (`2026-12-09`) | Evidence Class |
| :--- | :--- | :--- | :--- | :--- |
| **Node.js** | `https://nodejs.org/` | `https://github.com/nodejs/node` | `26.x` Active LTS (`24.22.1` local Maintenance LTS, `22.x` Maintenance LTS) | `DV` (local + web) |
| **pnpm** | `https://pnpm.io/` | `https://www.npmjs.com/package/pnpm` | `12.28.0` latest (`10.19.0` local) | `DV` (local + web) |
| **Turborepo** | `https://turborepo.dev/` | `https://github.com/vercel/turborepo` | `2.11.14` | `DV` (web) |
| **Next.js** | `https://nextjs.org/` | `https://github.com/vercel/next.js` | `16.5.1` | `DV` (web) |
| **React** | `https://react.dev/` | `https://www.npmjs.com/package/react` | `19.3.1` | `DV` (web) |
| **TypeScript** | `https://www.typescriptlang.org/` | `https://www.npmjs.com/package/typescript` | `7.0.2` (also `5.x` ecosystem) | `DV` (web) |
| **Tailwind CSS** | `https://tailwindcss.com/` | `https://www.npmjs.com/package/tailwindcss` | `4.3.5` | `DV` (web) |
| **shadcn/ui** | `https://ui.shadcn.com/` | `https://github.com/shadcn-ui/ui` | CLI `4.24.1` | `DV` (web) |
| **Lucide React** | `https://lucide.dev/` | `https://www.npmjs.com/package/lucide-react` | `1.89.0` | `DV` (web) |
| **ESLint** | `https://eslint.org/` | `https://www.npmjs.com/package/eslint` | `10.16.0` | `DV` (web) |
| **Prettier** | `https://prettier.io/` | `https://www.npmjs.com/package/prettier` | `3.10.2` | `DV` (web) |
| **Vitest** | `https://vitest.dev/` | `https://www.npmjs.com/package/vitest` | `5.1.2` | `DV` (web) |
| **Testing Library** | `https://testing-library.com/` | `https://www.npmjs.com/package/@testing-library/react` | `16.3.3` | `DV` (web) |
| **Playwright** | `https://playwright.dev/` | `https://github.com/microsoft/playwright` | `1.65.2` | `DV` (web) |
| **Zod** | `https://zod.dev/` | `https://www.npmjs.com/package/zod` | `4.6.7` | `DV` (web) |
| **Clerk Next.js** | `https://clerk.com/docs` | `https://www.npmjs.com/package/@clerk/nextjs` | `7.12.2` (deferred to `SPEC-008`) | `DV` (web) |
| **Python** | `https://www.python.org/` | `https://github.com/python/cpython` | `3.13.1` local (`3.13` supported) | `DV` (local + web) |
| **uv** | `https://docs.astral.sh/uv/` | `https://github.com/astral-sh/uv` | `0.13.13` latest (`0.12.4` local) | `DV` (local + web) |
| **FastAPI** | `https://fastapi.tiangolo.com/` | `https://github.com/fastapi/fastapi` | `0.166.0` | `DV` (web) |
| **Uvicorn** | `https://www.uvicorn.org/` | `https://pypi.org/project/uvicorn/` | `0.55.0` | `DV` (web) |
| **Pydantic** | `https://docs.pydantic.dev/` | `https://pypi.org/project/pydantic/` | `2.14.3` | `DV` (web) |
| **Pydantic Settings** | `https://docs.pydantic.dev/latest/concepts/pydantic_settings/` | `https://pypi.org/project/pydantic-settings/` | `2.16.4` | `DV` (web) |
| **HTTPX** | `https://www.python-httpx.org/` | `https://pypi.org/project/httpx/` | `0.29.0` | `DV` (web) |
| **Pytest** | `https://docs.pytest.org/` | `https://github.com/pytest-dev/pytest` | `9.2.0` | `DV` (web) |
| **pytest-asyncio** | `https://pytest-asyncio.readthedocs.io/` | `https://pypi.org/project/pytest-asyncio/` | `1.5.0` | `DV` (web) |
| **Ruff** | `https://docs.astral.sh/ruff/` | `https://github.com/astral-sh/ruff` | `0.17.6` | `DV` (web) |
| **mypy** | `https://mypy.readthedocs.io/` | `https://pypi.org/project/mypy/` | `2.4.1` | `DV` (web) |
| **import-linter** | `https://import-linter.readthedocs.io/` | `https://pypi.org/project/import-linter/` | `2.17` | `DV` (web) |
| **pip-audit** | `https://pypi.org/project/pip-audit/` | `https://github.com/pypa/pip-audit` | `2.10.1` | `DV` (web) |
| **SQLAlchemy** | `https://www.sqlalchemy.org/` | `https://pypi.org/project/SQLAlchemy/` | `2.1.10` (deferred to `SPEC-006`) | `DV` (web) |
| **Alembic** | `https://alembic.sqlalchemy.org/` | `https://pypi.org/project/alembic/` | `1.20.1` (deferred to `SPEC-006`) | `DV` (web) |
| **Psycopg 3** | `https://www.psycopg.org/psycopg3/` | `https://pypi.org/project/psycopg/` | `3.3.9` (deferred to `SPEC-006`) | `DV` (web) |
| **PostgreSQL** | `https://www.postgresql.org/` | `https://hub.docker.com/_/postgres` | `19.0` latest / `16+` min (deferred `SPEC-004`/`006`) | `DV` (web) |
| **Celery** | `https://docs.celeryq.dev/` | `https://pypi.org/project/celery/` | `5.7.0` (deferred `SPEC-015`) | `DV` (web) |
| **Valkey** | `https://valkey.io/` | `https://pypi.org/project/valkey/` | Server `9.1.1` / client `6.2.0` (deferred `SPEC-004`) | `DV` (web) |
| **boto3** | `https://boto3.amazonaws.com/v1/documentation/api/latest/index.html` | `https://pypi.org/project/boto3/` | `1.44.21` (deferred `SPEC-010`) | `DV` (web) |
| **OpenTelemetry** | `https://opentelemetry.io/` | `https://pypi.org/project/opentelemetry-api/` | `1.46.1` (deferred `SPEC-015`+) | `DV` (web) |
| **Structlog** | `https://www.structlog.org/` | `https://pypi.org/project/structlog/` | `26.1.0` | `DV` (web) |
