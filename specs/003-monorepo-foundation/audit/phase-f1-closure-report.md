# SPEC-003 Phase F.1: Final Verification & Pre-Merge Closure Report

- **Date:** `2026-12-10`
- **Branch / Base:** `chore/003-monorepo-foundation` / `f700812`
- **Status:** **Automated & Packaging Gates Passed (`100%`); Manual Browser Acceptance Pending (`T14.1` / `SPEC-003-AC-011`)**

---

## 1. Python Runtime Security & Conditional Retention (`3.13.15`)
- **Local Workspace Interpreter:** Isolated `uv`-managed `cpython-3.13.15-windows-x86_64-none` (system `C:\Python313\python.exe` `3.13.1` preserved untouched).
- **Official Release Comparison:** `python.org` released `3.13.16` (Sep 30, 2026, final regular bugfix) and `3.13.17` (Oct 21, 2026, special security release updating `pip 26.2.2` / `certifi 2026.10.19` for the eMudhra/emSign CA incident), followed by source-only `3.13.18` (Oct 25, 2026). `uv 0.12.4`'s bundled catalog provides up to `3.13.15`.
- **Approval Boundary:** Retained **conditionally for local `SPEC-003` development only**. **Not approved for production.** Production runtime security review (`3.13.17+` / `3.13.18` or `3.14` LTS) is required in `SPEC-004`, `SPEC-005`, and `SPEC-068`.

## 2. ESLint `9.39.5` Compatibility Exception (EOL)
- **Support Status:** Per `eslint.org/version-support`, `ESLint v9.x` reached **End of Life (EOL)** on **August 6, 2026** (final release `9.39.5` on July 10, 2026). It is **not maintained** upstream.
- **Reason for Local/SPEC-003 Exception:** `eslint-config-next@16.5.1` transitive plugins (`eslint-plugin-import@2.32.0`, `eslint-plugin-jsx-a11y@6.10.2`, `eslint-plugin-react@7.37.5`) declare `eslint ^9` peer constraints and fail strict peer checks under `eslint@10.16.0`.
- **Security Advisory Status:** `pnpm audit` reports `0` known vulnerabilities in `eslint@9.39.5`.
- **Affected Packages:** `@shipproof/config-eslint`, `@shipproof/contracts`, `@shipproof/api-client`, `@shipproof/ui`, `web`.
- **Governance:** Upgrade Owner: Frontend Lead | Review Date: `SPEC-005` / `SPEC-013` | Upgrade Trigger: `eslint-config-next` releasing ESLint 10-compatible plugins | Production/CI Implication: Dev/lint-only tool (not shipped in Next.js runtime bundle); must be reviewed in `SPEC-005` CI setup.

## 3. `esbuild` Ignored Build-Script Verification
- `pnpm install` ignored `esbuild` lifecycle scripts by default (`esbuild@0.28.2`).
- Inspection of `node_modules/.pnpm` confirms platform binaries (`@esbuild/win32-x64@0.28.2`, `@esbuild/linux-x64@0.28.2`, etc.) are delivered via `optionalDependencies`, not postinstall scripts.
- `pnpm --filter web exec esbuild --version` returned `0.28.2` (exit `0`), and `vitest` + `next build` succeeded cleanly without enabling any lifecycle scripts.

## 4. Warning Reconciliation & Packaging Reproducibility
- **`pytest-asyncio`:** Set `asyncio_default_fixture_loop_scope = "function"` in root `pyproject.toml` (warning eliminated).
- **`mypy` unused sections:** Moved `[tool.mypy]` overrides per-package into `apps/api/pyproject.toml` and `apps/worker/pyproject.toml` (warnings eliminated, `strict = true` preserved).
- **`StarletteDeprecationWarning` (`httpx` vs `httpx2`):** Upstream `starlette` warning when `httpx` is used with `TestClient`; `fastapi[standard]` uses `httpx`, so `httpx` is retained in `SPEC-003` without blindly installing `httpx2`.
- **`setuptools==84.2.1`:** Exact pin in `[build-system]` of both `apps/api/pyproject.toml` and `apps/worker/pyproject.toml` (`uv.lock` does not pin `[build-system]` build dependencies).
