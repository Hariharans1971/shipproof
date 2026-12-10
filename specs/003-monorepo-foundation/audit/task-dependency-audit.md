# SPEC-003 Phase C: Operational Task Dependency Audit (`FIND-003-01`, `FIND-003-06`)

## 1. Root Cause Identified (`FIND-003-01`)
In Phase B `tasks.md`, `T13` (`pnpm-lock.yaml`, `uv.lock`) was scheduled *after* `T02.2` (`prettier`), `T03.2` (`eslint`), `T05.1` (`tsc`), `T06`–`T07` (`uv run`, `mypy`, `ruff`, `pytest`, `lint-imports`), `T08`–`T10` (`vitest`, `next build`), and `T11` (`turbo`). While the graph had no cycles, it was **operationally impossible** because no packages were installed prior to `T13`.

## 2. Corrected Operational Sequence
1. **`T01` — Toolchain Preparation:** Verify/patch Python `3.13.17+`, Node `24.22.1`, `pnpm 10.19.0`, `uv 0.12.4`.
2. **`T02` — Root Manifests:** Create `package.json`, `pnpm-workspace.yaml`, `.prettierrc`, `.prettierignore`, `.env.example`, `turbo.json` (file creation + JSON/YAML syntax checks using `node` / `python` stdlib only).
3. **`T03` — Shared TS & ESLint Manifests:** Create `packages/config-typescript` and `packages/config-eslint` files.
4. **`T04` — Python Workspace & Package Manifests:** Create root `pyproject.toml` (including `pip-audit` in dev group), `apps/api/pyproject.toml`, `apps/worker/pyproject.toml`, and thin `package.json` wrappers (TOML/JSON syntax checks only).
5. **`T05` — Initial Dependency Resolution & Lockfile Generation:** Create minimal stub `packages/{contracts,api-client,ui}/package.json` and `apps/web/package.json` (or resolve root + workspace manifests), run `pnpm install` -> `pnpm-lock.yaml`, run `uv lock` + `uv sync --locked` -> `uv.lock` + `.venv/`.
6. **`T06` – `T10` — Source Implementation:** Implement `packages/contracts`, `apps/api`, `apps/worker`, `packages/api-client`, `packages/ui`, and `apps/web` using the already-installed dependencies.
7. **`T11` — Turborepo Integration:** Finalize & verify `turbo.json` task graph and cross-platform execution.
8. **`T12` — Automated & Isolation Tests:** Run Vitest, Pytest, OpenAPI-to-Zod parity, out-of-repo Python isolation, and Turbo cache invalidation tests.
9. **`T13` — Lockfile Reconciliation, Reproducibility & Audits:** Run `uv lock --check`, `uv sync --locked`, `pnpm install --frozen-lockfile`, `pnpm audit`, `uv run --locked pip-audit`, and transitive license review against final manifests.
10. **`T14` — Live Walking Skeleton & Full Quality/Build Gates.**
11. **`T15` — Repository Completeness & Governance Validators.**
12. **`T16` — Final Review & Phase G Human Merge Approval.**

## 3. Failure Propagation (`FIND-003-06`)
Replaced all semicolon-chained multi-gate commands (`cmd1; cmd2`) in `tasks.md` with individual command lines or fail-fast wrapper invocation so PowerShell 5.1 never swallows an earlier non-zero exit code.
