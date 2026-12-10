# SPEC-003 Phase E.1: Compatibility Resolution & Continuation Evidence

- **Date:** `2026-12-10`
- **Branch / Base:** `chore/003-monorepo-foundation` / `f700812`

---

## 1. Original Blockers & Product Owner Approvals
1. **Blocker 1 (Hatchling Editable Install Failure):** `uv sync --locked --all-packages` failed during `hatchling.build.build_editable` with `ValueError: Dev mode installations are unsupported when any path rewrite in the sources option changes a prefix rather than removes it`.
   - **Approved Resolution (`Option 1A`):** Replaced Hatchling with **`setuptools>=84.2.1,<85`** (`setuptools.build_meta`, `MIT`, `>=3.10`, PyPI `84.2.1` verified `2026-12-10`) using `[tool.setuptools] package-dir = { "shipproof_api" = "src" }` and `{ "shipproof_worker" = "src" }` with explicit `packages = [...]` excluding `tests/`. Preserves `SPEC-002` `apps/api/src/{core,domains,adapters,main.py}` and `apps/worker/src/` without architecture amendment.
2. **Blocker 2 (`eslint@10.16.0` Unmet Peers):** `pnpm install` reported unmet `eslint ^9` peers in `eslint-plugin-import@2.32.0`, `eslint-plugin-jsx-a11y@6.10.2`, `eslint-plugin-react@7.37.5`, and `eslint-config-next@16.5.1`.
   - **Approved Resolution (`Option 2A`):** Replaced `eslint@^10.16.0` with **`eslint@^9.39.5`** (`9.39.5`, `MIT`, `node >=21.1.0`; note npm flags `9.39.5` as deprecated/EOL, retained per Option 2A for `eslint-config-next@16.5.1` compatibility). Also updated `@vitejs/plugin-react` from `^4.3.4` to **`^6.3.1`** for `vite@8.4.2` peer compatibility, achieving **`0` unmet peer dependency warnings**. Retained `typescript@~6.0.3` (`6.0.3`).

## 2. Python Runtime Reconciliation (`3.13.15` vs `3.13.17+`)
- `uv python list 3.13` in `uv 0.12.4` confirmed **`cpython-3.13.15-windows-x86_64-none`** is the newest isolated `uv`-managed 3.13 build available (`3.13.17` is only available as a standalone `python.org` Windows installer, and `3.13.18` is source-only).
- `.venv` was provisioned with isolated `uv`-managed **`Python 3.13.15`** (`sys.executable` in `.venv`, leaving system `C:\Python313\python.exe` untouched). Explicit Product Owner confirmation is requested to accept `3.13.15` as the Phase E/F minimum (or authorize standalone `3.13.17` / `uv` upgrade).

## 3. Verification Evidence Summary
- `uv lock`, `uv lock --check`, `uv sync --locked --all-packages`: Exit `0` (`shipproof-api==0.1.0`, `shipproof-worker==0.1.0` + `63` third-party packages).
- `pnpm install` & `pnpm install --frozen-lockfile`: Exit `0` (`0` unmet peers).
- `16-point` Python isolation & wheel suite (`tests/test_python_isolation.py` + `uv run --locked lint-imports`): Exit `0`.
- `pnpm lint`, `pnpm format:check`, `pnpm typecheck`, `pnpm test`, `pnpm build`: All Exit `0`.
