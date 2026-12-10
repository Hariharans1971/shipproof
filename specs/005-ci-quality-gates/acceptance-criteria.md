# SPEC-005: Acceptance Criteria

| AC ID | Criterion | Verification Method |
| :--- | :--- | :--- |
| `SPEC-005-AC-001` | `SPEC-004` administrative closure is reconciled across `SPECIFICATION_REGISTER.md`, `BRANCH_PLAN.md`, `PROJECT_STATUS.md`, and `CHANGELOG.md` matching `0acd6e4` / `a212d3d`. | `verify_governance.py` & `git diff` |
| `SPEC-005-AC-002` | All third-party GitHub Actions in `.github/workflows/*.yml` are pinned to full 40-char commit SHAs with least-privilege `permissions` and `timeout-minutes`. | `actionlint` & `verify_spec_005.py` |
| `SPEC-005-AC-003` | `governance` job runs `verify_governance.py`, `verify_spec_001..005.py`, all fixture suites, `verify_repo_completeness.py --mode committed`, `specify integration status`, and `git diff --check`. | CI `governance` job |
| `SPEC-005-AC-004` | `quality-and-tests` job passes `pnpm install --frozen-lockfile`, `uv sync --locked`, `turbo run lint typecheck test build --force --concurrency=2`, `format:check`, `lint-imports`, and FastAPI `/api/v1/health`. | CI `quality-and-tests` job |
| `SPEC-005-AC-005` | `contracts-parity` job executes `tests/test_openapi_zod_parity.py` on Linux with both `Node 24.22.1` and `Python 3.13.15` without silent skips. | CI `contracts-parity` job |
| `SPEC-005-AC-006` | `infra-smoke` job boots disposable Compose services, passes `verify_infra_smoke.py`, and tears down CI volumes in `always()`. | CI `infra-smoke` job |
| `SPEC-005-AC-007` | `security` job passes `actionlint`, `gitleaks`, `pip-audit`, `pnpm audit`, `osv-scanner`, and `trivy` with `0` unmitigated High/Critical findings. | CI `security` job |
| `SPEC-005-AC-008` | `windows-compat` job passes `uv` and `pnpm` unit/typecheck parity on `windows-latest`. | CI `windows-compat` job |
| `SPEC-005-AC-009` | `release-source-gate` rejects non-`release/*`/`hotfix/*` PRs targeting `main` and surfaces `INC-001` ancestry/tree checks. | Negative PR/fixture test |
| `SPEC-005-AC-010` | Controlled negative fixtures prove CI/validators detect failing tests, type errors, format drift, import violations, missing docs, invalid workflows, lockfile drift, synthetic secrets, contract mismatches, and infra auth failures. | `test_spec_005_validators.py` |
| `SPEC-005-AC-011` | `verify_repo_completeness.py` covers all mandatory `SPEC-005` documents across `working`, `staged`, and `committed` modes. | `test_repo_completeness.py` |
| `SPEC-005-AC-012` | Product Owner branch-protection checklist documents exact ruleset settings and verified check names without auto-modifying GitHub rulesets. | [branch-protection-plan.md](./branch-protection-plan.md) |
