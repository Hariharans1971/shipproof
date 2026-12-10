# Technology Version Matrix (`SPEC-003` Phase A)

- **Research Date:** `2026-12-09`
- **Important:** `SPEC-002` versions were re-verified independently on `2026-12-09`. Lockfile resolution (`pnpm-lock.yaml`, `uv.lock`) remains **Untested** until Phase C/Implementation authorization.

## 1. JavaScript / TypeScript Ecosystem

| Technology | Latest Verified (`2026-12-09`) | Recommended Range (`SPEC-003`) | Runtime Req | License | Win / Linux | Scope | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Node.js** | `26.x` Active LTS (`24.22.1` Maint. LTS) | `>=24.22.1 <27` | Win/Linux x64/ARM64 | MIT | Both | **SPEC-003** | `DV` |
| **pnpm** | `12.28.0` (`10.19.0` local) | `>=10.19.0 <13` (pin exact in `packageManager`) | Node `18.12+` | MIT | Both | **SPEC-003** | `DV` |
| **Turborepo** | `2.11.14` | `^2.11.0` | Node `20+` / `22+` | MIT | Both | **SPEC-003** | `DV` |
| **Next.js** | `16.5.1` | `^16.5.1` | Node `22+`, React `19.x` | MIT | Both | **SPEC-003** | `DC` |
| **React / React DOM** | `19.3.1` | `^19.3.1` | Browser / Node SSR | MIT | Both | **SPEC-003** | `DC` |
| **TypeScript** | `7.0.2` (`latest`), `6.0.3` (`<6.1.0`) | `~6.0.3` (fallback `^5.8.0`) | Node `16.20+` | Apache-2.0 | Both | **SPEC-003** | `DV` (`7.0.2` rejected) |
| **Tailwind CSS** | `4.3.5` | `^4.3.5` (`@tailwindcss/postcss`) | Node `20+` | MIT | Both | **SPEC-003** | `DC` |
| **shadcn/ui CLI** | `4.24.1` | `4.24.1` (dev/CLI) | Node `20+`, Tailwind v4 | MIT | Both | **SPEC-003** | `DC` |
| **Lucide React** | `1.89.0` | `^1.89.0` | React `18/19` | ISC | Both | **SPEC-003** | `DC` |
| **Zod** | `4.6.7` | `^4.6.7` | TS `5+` | MIT | Both | **SPEC-003** | `DC` |
| **ESLint** | `10.16.0` | `^10.16.0` | Node `^20.19 \|\| ^22.13 \|\| >=24` | MIT | Both | **SPEC-003** | `DV` (metadata ok) |
| **Prettier** | `3.10.2` | `^3.10.2` | Node `18+` | MIT | Both | **SPEC-003** | `DC` |
| **Vitest** | `5.1.2` | `^5.1.2` | Node `22+` | MIT | Both | **SPEC-003** | `DC` |
| **@testing-library/react** | `16.3.3` | `^16.3.3` | React `19.x` | MIT | Both | **SPEC-003** | `DC` |
| **Playwright** | `1.65.2` | `^1.65.2` (smoke in `SPEC-005`/`029`) | Node `22+` | Apache-2.0 | Both | **Deferred (`SPEC-005`/`029`)** | `DC` |
| **@clerk/nextjs** | `7.12.4` | `^7.12.4` | Next.js `15/16` | MIT | Both | **Deferred (`SPEC-008`)** | `DV` |

## 2. Python Ecosystem

| Technology | Latest Verified (`2026-12-09`) | Recommended Range (`SPEC-003`) | Runtime Req | License | Win / Linux | Scope | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Python** | `3.13.1` local (`3.13.17` bin / `3.13.18` src) | `>=3.13,<3.14` (patch `3.13.1` -> `3.13.17+`) | Win/Linux | PSF-2.0 | Both | **SPEC-003** | `DV` |
| **uv** | `0.13.13` (`0.12.4` local) | `>=0.12.4` | Win/Linux | Apache-2.0 OR MIT | Both | **SPEC-003** | `DV` |
| **FastAPI** | `0.166.0` | `>=0.166.0,<0.167` | Python `3.10+`, Pydantic v2 | MIT | Both | **SPEC-003** | `DC` |
| **Uvicorn** | `0.56.0` | `>=0.56.0,<0.57` | Python `3.11+` | BSD-3-Clause | Both | **SPEC-003** | `DV` |
| **Pydantic** | `2.14.4` | `>=2.14.4,<3.0` | Python `3.10+` | MIT | Both | **SPEC-003** | `DV` |
| **pydantic-settings** | `2.16.4` | `>=2.16.4,<3.0` | Pydantic v2 | MIT | Both | **SPEC-003** | `DC` |
| **HTTPX** | `0.29.0` | `>=0.29.0,<0.30` | Python `3.10+` | BSD-3-Clause | Both | **SPEC-003** | `DC` |
| **structlog** | `26.1.0` | `>=26.1.0,<27.0` | Python `3.10+` | MIT OR Apache-2.0 | Both | **SPEC-003** | `DC` |
| **pytest** | `9.2.0` | `>=9.2.0,<10.0` | Python `3.10+` | MIT | Both | **SPEC-003** | `DC` |
| **pytest-asyncio** | `1.5.0` | `>=1.5.0,<2.0` | Pytest `8+`/`9+` | Apache-2.0 | Both | **SPEC-003** | `DC` |
| **ruff** | `0.17.6` | `>=0.17.6,<0.18` | Win/Linux | MIT | Both | **SPEC-003** | `DC` |
| **mypy** | `2.4.1` | `>=2.4.1,<3.0` | Python `3.10+` | MIT | Both | **SPEC-003** | `DC` |
| **import-linter** | `2.17` | `>=2.17,<3.0` | Python `3.10+` | BSD-2-Clause | Both | **SPEC-003** / `005` | `DC` |
| **pip-audit** | `2.10.1` | `>=2.10.1` | Python `3.10+` | Apache-2.0 | Both | **Deferred (`SPEC-005`)** | `DC` |

## 3. Downstream Compatibility Packages (Not Installed in `SPEC-003`)

| Technology | Latest Verified (`2026-12-09`) | License | Target Spec | Compatibility Notes |
| :--- | :--- | :--- | :--- | :--- |
| **SQLAlchemy** | `2.1.10` | MIT | `SPEC-006` | Python `3.13` compatible; async + `psycopg 3`. |
| **Alembic** | `1.20.1` | MIT | `SPEC-006` | Requires SQLAlchemy `2.x`. |
| **psycopg[binary]** | `3.3.10` | LGPL-3.0-only | `SPEC-006` | Unmodified external dependency per `LICENSE_REGISTER.md`. |
| **PostgreSQL** | `19.0` (min `16+`) | PostgreSQL | `SPEC-004`/`006` | Containerized in `SPEC-004`. |
| **Celery** | `5.7.0` | BSD-3-Clause | `SPEC-015` | Linux Docker worker only (`prefork` unsupported on Windows). |
| **Valkey** | Server `9.1.1` / `valkey` `6.2.0` | BSD-3-Clause | `SPEC-004`/`015` | Preferred over Redis 7.4+/8.0+. |
| **boto3** | `1.44.21` | Apache-2.0 | `SPEC-010` | S3-compatible client for SeaweedFS / R2 / AWS S3. |
| **opentelemetry-api** | `1.46.1` | Apache-2.0 | `SPEC-015`+ | Traces & AI token telemetry. |
