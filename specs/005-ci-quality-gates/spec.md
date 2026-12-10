# SPEC-005: CI/CD and Quality Gates — Formal Specification

- **Specification ID:** `SPEC-005`
- **Title:** CI/CD and Quality Gates
- **Branch:** `chore/005-ci-quality-gates` (base `0acd6e4` on `develop`)
- **Target Release:** `v0.1.0` (MVP target `v0.3.0`)
- **Dependencies:** `SPEC-004` (`Merged` at `0acd6e4`, PR #8)
- **Status:** `In Progress` (Phases A–C; awaiting Phase D Implementation Authorization)

---

## 1. Objective & Scope

Establish ShipProof's automated GitHub Actions CI/CD pipelines, cross-language quality gates, minimal practical security scanning, toolchain reproducibility, and branch-protection governance targeting the `v0.3.0` MVP while preserving the 70-specification roadmap.

### In Scope
1. Modular GitHub Actions workflows (PRs to `develop`/`main`, pushes to protected/release branches, `workflow_dispatch`).
2. Least-privilege `permissions`, `concurrency` cancellation, job `timeout-minutes`, safe caching, frozen installs, and full commit-SHA pinning of third-party actions.
3. Automated governance, Spec Kit integrity, `SPEC-001`–`SPEC-005` validators, `verify_repo_completeness.py --mode committed`, and `git diff --check`.
4. Frontend/shared package gates (`pnpm --frozen-lockfile`, ESLint, `tsc --noEmit`, Prettier, Vitest, `next build`) and backend/worker gates (`uv sync --locked`, Ruff, `mypy`, `import-linter`, Pytest, wheel isolation, FastAPI `/api/v1/health`).
5. Cross-language Linux OpenAPI/Zod parity (`tests/test_openapi_zod_parity.py`) with both Node.js and Python installed.
6. Disposable CI Docker Compose smoke verification (`postgres`, `valkey`, `seaweedfs`) and cleanup.
7. Minimal security gates (`gitleaks`, `osv-scanner`, `pip-audit`, `pnpm audit`, `actionlint`, `trivy` container/config scan) with documented severity thresholds and exception lifecycle.
8. Minimal Windows compatibility job (`apps/api`, `apps/worker`, `packages/*` unit/typecheck parity) and Product Owner branch-protection ruleset checklist (`INC-001` release-source & ancestry gates).

### Out of Scope
- Implementing workflow YAML files before Phase D authorization.
- Production cloud deployment CD (`SPEC-068`), enterprise compliance automation (`SPEC-053`, `SPEC-061`), or mandatory blocking on unavailable external services (CodeRabbit, private-repo CodeQL without GHAS).

---

## 2. Functional Requirements (`SPEC-005-FR-001` – `SPEC-005-FR-014`)

| ID | Requirement | Verification |
| :--- | :--- | :--- |
| `SPEC-005-FR-001` | Provide modular GitHub Actions CI workflow(s) triggered on `pull_request` (`develop`, `main`), `push` (`develop`, `main`, `release/*`), and `workflow_dispatch`. | `actionlint` & `verify_spec_005.py` |
| `SPEC-005-FR-002` | Enforce `permissions: contents: read` default, job-level least privilege, `concurrency` cancel-in-progress, explicit `timeout-minutes`, and full-SHA-pinned third-party actions. | `actionlint` & `verify_spec_005.py` |
| `SPEC-005-FR-003` | Execute governance, `SPEC-001`–`SPEC-005` validators, all validator fixture suites, `verify_repo_completeness.py --mode committed --ref HEAD`, `specify integration status`, and `git diff --check`. | CI `governance` job |
| `SPEC-005-FR-004` | Execute frontend & shared package gates (`pnpm install --frozen-lockfile --strict-peer-dependencies`, `lint`, `typecheck`, `format:check`, `test`, `build`) with bounded concurrency (`--concurrency=2`). | CI `frontend` job |
| `SPEC-005-FR-005` | Execute backend & worker gates (`uv sync --locked --all-packages`, `ruff check`, `ruff format --check`, per-package `mypy`, `lint-imports`, `pytest`, FastAPI `/api/v1/health`). | CI `backend` job |
| `SPEC-005-FR-006` | Execute cross-language OpenAPI/Zod contract parity (`tests/test_openapi_zod_parity.py`) on Linux with both `Node 24.22.1` and `Python 3.13.15` (`uv 0.12.4`, `pnpm 10.19.0`) present. | CI `contracts` job |
| `SPEC-005-FR-007` | Execute disposable CI Docker Compose smoke verification (`verify_infra_smoke.py`) validating PostgreSQL, Valkey, SeaweedFS auth, anonymous denial, SHA-256 integrity, loopback bindings, and cleanup (`docker compose down -v` in CI `always()`). | CI `infra-smoke` job |
| `SPEC-005-FR-008` | Execute minimal Windows compatibility check covering `uv` + `pnpm` unit/typecheck parity on `windows-latest`. | CI `windows-compat` job |
| `SPEC-005-FR-009` | Execute security gates: `gitleaks` secret scan, `actionlint` workflow lint, `pip-audit` + `pnpm audit` + `osv-scanner` CVE/license audit, and `trivy` container/config scan. | CI `security` job |
| `SPEC-005-FR-010` | Provide release-source validation job on PRs targeting `main` verifying source branch (`release/*` or `hotfix/*`), `INC-001` ancestry/tree check, and zero omitted release files. | CI `release-gate` job |
| `SPEC-005-FR-011` | Pin CI Node (`24.22.1` via `.nvmrc`), Python (`3.13.15` via `.python-version`), `pnpm` (`10.19.0` via `packageManager`), and `uv` (`0.12.4`) to match local baseline. | [toolchain-compatibility-matrix.md](./toolchain-compatibility-matrix.md) |
| `SPEC-005-FR-012` | Keep CodeRabbit manual/non-blocking (`auto_review` / Autofix disabled) and exclude unavailable private-repo CodeQL unless GHAS/public plan is confirmed. | [security-gate-matrix.md](./security-gate-matrix.md) |
| `SPEC-005-FR-013` | Provide controlled positive/negative CI fixture tests (`verify_spec_005.py` + `test_spec_005_validators.py`) detecting workflow/lint/type/format/contract/secret/lockfile failures. | `test_spec_005_validators.py` |
| `SPEC-005-FR-014` | Provide Product Owner branch-protection & ruleset configuration checklist (`shipproof-main-protection`, `shipproof-develop-protection`) without auto-modifying GitHub settings. | [branch-protection-plan.md](./branch-protection-plan.md) |

---

## 3. Non-Functional Requirements (`SPEC-005-NFR-001` – `SPEC-005-NFR-008`)

| ID | Requirement | Target |
| :--- | :--- | :--- |
| `SPEC-005-NFR-001` | **Supply-Chain Integrity:** All third-party GitHub Actions pinned to full 40-char commit SHAs; never use `pull_request_target` with untrusted code or expose secrets to fork PRs. | `100%` SHA-pinned |
| `SPEC-005-NFR-002` | **Resource Boundedness:** Use `--concurrency=2` for Turborepo and explicit `timeout-minutes` (`<= 20` min per job) to prevent memory/hang failures. | `0` unbounded jobs |
| `SPEC-005-NFR-003` | **Stable Check Names:** Required status-check names remain stable across PRs and are only added to rulesets after first green GitHub execution. | Exact job IDs |
| `SPEC-005-NFR-004` | **CI Isolation:** CI Docker Compose runs use ephemeral runner storage and `always()` teardown without touching developer local volumes. | Isolated CI |
| `SPEC-005-NFR-005` | **File-Size Ceiling:** All manually maintained files remain `<= 999` lines (target `100`–`400`). | `< 1000` lines |
| `SPEC-005-NFR-006` | **Zero Silent Skips:** Cross-language parity tests fail rather than silently skipping when runtimes are missing. | `0` silent skips |
| `SPEC-005-NFR-007` | **License & Plan Compliance:** Selected CI tools use permissive OSS licenses (`MIT`/`Apache-2.0`/`MPL-2.0`) and operate on GitHub Free/public or private repo constraints. | `0` AGPL/SSPL |
| `SPEC-005-NFR-008` | **Honest Evidence:** Distinguish local dry-run verification from actual GitHub-hosted CI execution. | Explicit in `verification.md` |
