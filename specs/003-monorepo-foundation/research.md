# SPEC-003: Phase A Research Summary

- **Research Date:** `2026-12-09`
- **Branch:** `chore/003-monorepo-foundation` (`f700812`)
- **Scope:** Environment discovery, official package/runtime research, reference repository analysis, monorepo & walking-skeleton design, compatibility & license validation.

---

## 1. Key Findings

1. **Repository & `SPEC-002` Closure:** `SPEC-002` was merged into `develop` via PR #6 at `f700812` (`2026-12-09`). Historical status files (`PROJECT_STATUS.md`, `CHANGELOG.md`, `docs/releases/BRANCH_PLAN.md`, `docs/releases/SPECIFICATION_REGISTER.md`) were updated to reflect `SPEC-002` `Merged`.
2. **Local Environment Readiness (Windows 11 / PowerShell 5.1):**
   - **Ready:** Git `2.53.0.windows.1`, Node.js `v24.22.1` (Maintenance LTS), npm `11.6.2`, pnpm `10.19.0`, Python `3.13.1` (`py -0p`), `uv` `0.12.4`, Docker `29.9.3`, Docker Compose `v5.7.0`.
   - **Missing / Deferred:** PowerShell 7+ (`pwsh`) is missing (PS `5.1.26100.10068` used); WSL shows only `docker-desktop` (`Stopped`, WSL 2) with no Ubuntu distribution installed; `pnpm` (`10.19.0` vs `12.28.0`) and `uv` (`0.12.4` vs `0.13.13`) are functional but behind latest stable.
3. **Runtime & Stack Alignment:**
   - **Node.js `24.22.1` (LTS)** and **Python `3.13.1`** are installed locally and satisfy all `SPEC-003` JS/TS (`Next.js 16.5.1`, `React 19.3.1`, `Turborepo 2.11.14`, `Vitest 5.1.2`, `TypeScript 7.0.2` or `5.x`) and Python (`FastAPI 0.166.0`, `Pydantic 2.14.3`, `Uvicorn 0.55.0`, `Ruff 0.17.6`, `mypy 2.4.1`, `pytest 9.2.0`) requirements.
   - **Tailwind CSS v4 (`4.3.5`) + `shadcn` CLI (`4.24.1`)** use CSS-first `@theme` configuration rather than `tailwind.config.js`.
4. **Workspace Strategy:**
   - **JS/TS:** `pnpm-workspace.yaml` (`apps/*`, `packages/*`) + `turbo.json` (`^build`, `lint`, `typecheck`, `test`, `dev`).
   - **Python:** Root `pyproject.toml` with `[tool.uv.workspace]` (`members = ["apps/*"]`), single root `uv.lock` and `.venv`, and cross-platform scripts invoked via `turbo.json`.

---

## 2. Detailed Research Documents

| Topic | Document |
| :--- | :--- |
| Local Environment | [environment-inventory.md](./research/environment-inventory.md) |
| Official Sources | [source-register.md](./research/source-register.md) |
| Version Matrix | [technology-version-matrix.md](./research/technology-version-matrix.md) |
| Dependency Compatibility | [dependency-compatibility.md](./research/dependency-compatibility.md) |
| License Review | [license-review.md](./research/license-review.md) |
| Reference Repositories | [reference-repositories.md](./research/reference-repositories.md) |
| Monorepo Tooling | [monorepo-tooling.md](./research/monorepo-tooling.md) |
| Frontend Foundation | [frontend-foundation.md](./research/frontend-foundation.md) |
| Backend Foundation | [backend-foundation.md](./research/backend-foundation.md) |
| Python Workspace | [python-workspace.md](./research/python-workspace.md) |
| Shared Packages | [shared-packages.md](./research/shared-packages.md) |
| Cross-Platform Dev | [cross-platform-development.md](./research/cross-platform-development.md) |
| Development Workflow | [development-workflow.md](./research/development-workflow.md) |
| Testing & Quality | [testing-and-quality.md](./research/testing-and-quality.md) |
| Walking Skeleton | [walking-skeleton.md](./research/walking-skeleton.md) |
| Dependency Scope | [dependency-scope.md](./research/dependency-scope.md) |
| Risk Register | [risk-register.md](./research/risk-register.md) |
| Open Questions | [open-questions.md](./research/open-questions.md) |
| Phase A.1 Compatibility | [phase-a1-compatibility-report.md](./research/phase-a1-compatibility-report.md) |
| Toolchain Baseline | [toolchain-baseline.md](./research/toolchain-baseline.md) |
| Decision Docket | [decision-docket.md](./research/decision-docket.md) |
