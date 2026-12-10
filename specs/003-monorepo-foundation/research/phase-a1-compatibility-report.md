# SPEC-003 Phase A.1: Targeted Dependency Compatibility Report

- **Verification Date:** `2026-12-09`
- **Method:** Direct read-only queries against `https://registry.npmjs.org/<pkg>/latest` and `https://pypi.org/pypi/<pkg>/json` (zero installations, zero lockfiles generated).

---

## 1. Version Corrections from Phase A

| Package | Phase A Reported | Direct Registry Verified (`2026-12-09`) | Action / Status |
| :--- | :--- | :--- | :--- |
| `typescript` | `7.0.2` (candidate) | `7.0.2` (`latest`), `6.0.3` (`<6.1.0`) | **Rejected `7.0.2`:** `eslint-config-next@16.5.1` and `typescript-eslint@8.75.0` require `>=4.8.4 <6.1.0`. Recommend **`~6.0.3`**. |
| `pydantic` | `2.14.3` | **`2.14.4`** | Corrected to `2.14.4`. |
| `uvicorn` | `0.55.0` | **`0.56.0`** | Corrected to `0.56.0`. |
| `psycopg` | `3.3.9` | **`3.3.10`** (`SPEC-006` deferred) | Corrected to `3.3.10`. |
| `@clerk/nextjs` | `7.12.2` | **`7.12.4`** (`SPEC-008` deferred) | Corrected to `7.12.4`. |
| `valkey` (PyPI) | `6.2.0` | **`6.2.0`** (`MIT` client) | Verified (`SPEC-004`/`015` deferred). |
| `Python 3.13` | `3.13.1` (local) | `3.13.18` (source security), `3.13.17` (last binary) | Recommend security patch upgrade (`3.13.1` -> `3.13.17`+) before implementation. |

---

## 2. Compatibility Groups (A–G)

> **Distinction:** `Metadata-Compatible` means published `engines`, `peerDependencies`, `Requires-Python`, and `Requires-Dist` align. **Runtime-Verified** remains **`Not Yet Tested`** until Phase C (`pnpm install`, `uv sync`, `build`, `test`).

| Group | Components | Registry Metadata Alignment | Status | Remaining Untested Validation |
| :--- | :--- | :--- | :--- | :--- |
| **A** | `next@16.5.1`, `react@19.3.1`, `react-dom@19.3.1`, `typescript@6.0.3` | `next` requires Node `>=20.9.0`, React `^18.2.0 \|\| ^19.0.0`; `react-dom` requires `react@^19.3.1`; `ts@6.0.3` satisfies `<6.1.0`. | **Metadata-Compatible** | `next build` + `tsc --noEmit` in Phase C. |
| **B** | `eslint@10.16.0`, `eslint-config-next@16.5.1`, `typescript-eslint@8.75.0` | `eslint-config-next` requires `eslint>=9.0.0`, `ts>=4.8.4 <6.1.0`; `typescript-eslint` requires `eslint ^8.57 \|\| ^9 \|\| ^10`, `ts>=4.8.4 <6.1.0`. | **Metadata-Compatible** | ESLint 10 flat-config runtime check with `eslint-config-next` in Phase C. |
| **C** | `vitest@5.1.2`, `vite` (`^6.4\|\|^7\|\|^8`), `@testing-library/react@16.3.3`, `jsdom@31.0.1` | `vitest` requires Node `^22.12 \|\| ^24 \|\| >=26`; RTL requires React `^18 \|\| ^19`; `jsdom@31` requires Node `^22.22.2 \|\| ^24.15 \|\| >=26` (satisfied by `24.22.1`). | **Metadata-Compatible** | `vitest run` React 19 + `jsdom` execution. |
| **D** | `tailwindcss@4.3.5`, `@tailwindcss/postcss@4.3.5`, `shadcn@4.24.1`, `lucide-react@1.89.0`, `packages/ui` | `shadcn` requires Node `>=20.18.1`; `lucide-react` accepts React `16.5–19.x`. | **Metadata-Compatible** | Tailwind v4 `@theme` CSS compilation inside `apps/web` + `packages/ui`. |
| **E** | `fastapi@0.166.0`, `starlette@1.10.0`, `pydantic@2.14.4`, `pydantic-settings@2.16.4`, `httpx@0.29.0`, `uvicorn@0.56.0` | All require Python `>=3.10`/`>=3.11`; FastAPI requires `starlette>=1.6.0`, `pydantic>=2.9.0`. | **Metadata-Compatible** | `uv lock` + `uvicorn` startup + `TestClient` `/api/v1/health`. |
| **F** | `Python 3.13`, `pytest@9.2.0`, `pytest-asyncio@1.5.0`, `ruff@0.17.6`, `mypy@2.4.1`, `import-linter@2.17` | All require Python `>=3.10`/`>=3.11`; Windows/Linux wheels published. | **Metadata-Compatible** | `uv run pytest`, `ruff`, `mypy --strict`, `lint-imports`. |
| **G** | `turbo@2.11.14`, `pnpm@10.19.0` (or `12.28.0`), `uv@0.12.4` (or `0.13.13`), Python wrappers | `turbo` + `pnpm` workspace + `uv` workspace + Node/Python cross-platform wrappers. | **Metadata-Compatible** | `turbo build/lint/typecheck/test/dev` on Windows PS 5.1 & Linux. |
