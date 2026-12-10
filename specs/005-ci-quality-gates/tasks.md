# SPEC-005: Task Breakdown

**Workflow:** [`BOUNDED_ITERATION_WORKFLOW.md`](../../docs/governance/BOUNDED_ITERATION_WORKFLOW.md) (1 task at a time, max 3 attempts, real evidence required).

## Phases A–C
- [x] **SPEC-005-TASK-001:** Verify `develop` baseline (`0acd6e4`, PR #8, tree match `a212d3d`) and complete `SPEC-004` administrative closure (`SPECIFICATION_REGISTER.md`, `BRANCH_PLAN.md`, `PROJECT_STATUS.md`, `CHANGELOG.md`).
- [x] **SPEC-005-TASK-002:** Complete Phases A & A.1 upstream research (14 reference repos, exact commit SHAs/tags, licenses, GitHub plan/visibility constraints, Docker & resource limits).
- [x] **SPEC-005-TASK-003:** Author canonical `SPEC-005` specification, plan, decisions, acceptance criteria, quickstart, verification, and supporting matrices (`specs/005-ci-quality-gates/*`).
- [x] **SPEC-005-TASK-004:** Author `scripts/verify_spec_005.py`, `scripts/test_spec_005_validators.py`, and extend `scripts/verify_repo_completeness.py` + `scripts/test_repo_completeness.py` for `SPEC-005`.

## Phases D–F (Local Implementation & Verification Complete)
- [x] **SPEC-005-TASK-005** *(depends on TASK-004, Phase D approval)*: Implemented `.github/workflows/ci.yml` with SHA-pinned actions, least-privilege permissions, timeouts, concurrency, `scripts/verify_ci_gate.py`, `scripts/verify_release_source.py`, and digest-pinned `compose.yaml`.
- [x] **SPEC-005-TASK-006** *(depends on TASK-005)*: Implemented `.github/dependabot.yml` (`uv`, `npm`, `github-actions`) and manual-only `.coderabbit.yaml` (`auto_review.enabled: false`).
- [x] **SPEC-005-TASK-007** *(depends on TASK-005)*: Implemented controlled positive/negative fixture tests in `scripts/test_spec_005_validators.py` (`6/6` suites passed).
- [x] **SPEC-005-TASK-008** *(depends on TASK-005, TASK-007)*: Ran local governance, `SPEC-001`–`005` validators, completeness, Turbo (`24/24`, `--concurrency=2`), Prettier, `uv` (`14/14` Pytest, `2/2` import-linter), `pip-audit`, `pnpm audit`, and digest-pinned `verify_infra_smoke.py`; updated `verification.md` distinguishing local vs. GitHub-hosted runs.

## Phase G (Pending Authorization & Hosted CI Run)
- [ ] **SPEC-005-TASK-009** *(depends on TASK-008, Phase G PR)*: Push `chore/005-ci-quality-gates`, verify actual GitHub Actions check names on PR against `develop`, and execute Product Owner ruleset checklist (`shipproof-develop-protection`, `shipproof-main-protection`).
