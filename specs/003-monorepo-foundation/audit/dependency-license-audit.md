# SPEC-003 Phase C: Dependency, Lockfile & License Audit (`FIND-003-03`, `FIND-003-04`)

## 1. Lockfile & Command Semantics (`uv` & `pnpm`)
- **Initial JS Resolution (Phase E `T05`):** `pnpm install` (generates `pnpm-lock.yaml`).
- **Frozen JS Verification (Phase F `T13` / CI):** `pnpm install --frozen-lockfile`.
- **Initial Python Resolution (Phase E `T05`):** `uv lock` (generates root `uv.lock`) followed by `uv sync --locked`.
- **Lockfile Freshness & Consistency (Phase F `T13` / CI):** `uv lock --check` (verifies `pyproject.toml` agrees with `uv.lock` without modifying `.venv`) and `uv sync --locked` (aborts if `pyproject.toml` drifted from `uv.lock`).
- **Locked Execution:** `uv run --locked <cmd>` (replaces `--frozen` in local/CI tasks so manifest drift is never silently ignored).
- **Reproducible Audit Tool:** Declare `pip-audit>=2.10.1` explicitly in root `[dependency-groups] dev` so `uv run --locked pip-audit` is deterministic.

## 2. Direct vs. Transitive License & Vulnerability Boundaries
- **Direct Dependencies:** All `SPEC-003` direct candidates use permissive licenses (`MIT`, `Apache-2.0`, `ISC`, `BSD-2/3-Clause`, `PSF-2.0`). `typescript@7.0.2` remains **Rejected** due to `<6.1.0` peer constraints in `eslint-config-next@16.5.1` and `typescript-eslint@8.75.0` (`~6.0.3` recommended, `^5.8.0` fallback).
- **Transitive Dependencies:** Transitive licenses and CVEs remain **`Not Yet Verified`** until `pnpm-lock.yaml` and `uv.lock` are generated in Phase E and audited in `T13.3` (`pnpm audit`, `uv run --locked pip-audit`, lockfile license check).
- **Security Scope:** Defensive local manifest/lockfile audits only; no live-target testing.
