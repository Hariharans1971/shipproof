# SPEC-003 Phase C: Turborepo Task Runner Audit (`FIND-003-04`, `FIND-003-06`, `FIND-003-09`)

- **Verified Official Syntax (`turborepo.dev`):**
  - Replaced invalid/fragile `../../pyproject.toml` and `../../uv.lock` references with **`$TURBO_DEFAULT$`** + **`$TURBO_ROOT$/pyproject.toml`** + **`$TURBO_ROOT$/uv.lock`**.
  - Added `$TURBO_ROOT$/package.json` and `$TURBO_ROOT$/pnpm-lock.yaml` to `globalDependencies`, plus `globalEnv` / task `env` (`NEXT_PUBLIC_API_URL`, `APP_ENV`) so env changes invalidate `build` and `test` caches appropriately.
- **Python Task Wrappers:**
  - `apps/api/package.json` and `apps/worker/package.json` invoke `uv run --locked ...` (not `--frozen`, ensuring `pyproject.toml` drift fails loudly).
  - `build` task on Python wrappers runs `uv lock --check` (or `uv build --wheel --out-dir dist` check) so `pnpm build` validates Python packaging without stale cache passes.
  - `dev` task uses `"cache": false, "persistent": true`.
- **Cross-Platform & Failure Propagation:**
  - Zero `&&`, `||`, `rm -rf`, `export`, or semicolon-chained multi-gate commands in `package.json` / `turbo.json`; Turborepo propagates non-zero exit codes from any workspace task directly to the root exit code.
- **Planned Cache Invalidation Tests (`T12.5`):** Verify cache miss on edits to Python `src/**`, `uv.lock`, `pyproject.toml`, `packages/config-typescript`, `packages/contracts`, and `NEXT_PUBLIC_API_URL`.
