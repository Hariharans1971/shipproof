# SPEC-005: Verification Evidence (Phases A–F)

**Branch:** `chore/005-ci-quality-gates`
**Base Commit:** `0acd6e4` (`SPEC-004` merged via PR #8; tree matches `a212d3d`)
**Status:** `Phases D–F Local Verification Complete` (Pending Phase G Authorization & GitHub-Hosted CI Execution)

---

## 1. Local Verification Matrix (Executed in Phase F)

| Check | Exact Command | Result |
| :--- | :--- | :--- |
| Compose config & health | `docker compose config --quiet` & `docker compose up -d --wait` & `docker compose ps` | **Passed** (all 3 digest-pinned services `healthy`) |
| Infra smoke (PG, Valkey, S3) | `python scripts/verify_infra_smoke.py` | **Passed in Phase F** (digest-pinned `compose.yaml`, `exit=0`; Phase G re-run blocked because Docker Desktop daemon is stopped; `docker compose config --quiet` **Passed**) |
| Monorepo quality gates | `pnpm exec turbo run lint typecheck test build --force --concurrency=2` | **Passed** (`24/24` tasks) |
| Formatting | `pnpm run format:check` | **Passed** (`All matched files use Prettier code style!`) |
| Python lock & boundaries | `uv lock --check` & `uv run --locked lint-imports` | **Passed** (`66` packages, `2/2` contracts kept) |
| Python test suite | `uv run --locked pytest` | **Passed** (`14/14` passed, `1` preserved Starlette `httpx` warning) |
| Dependency CVE audits | `uv run --locked pip-audit` & `pnpm audit --audit-level=high` | **Passed** (`0` known vulnerabilities) |
| Governance & spec validators | `verify_governance.py`, `verify_spec_001..005.py`, `verify_repo_completeness.py` | **Passed** (`exit=0`) |
| Validator & negative fixtures | `test_validators.py` (`3/3`), `test_spec_002` (`28/28`), `003` (`18/18`), `004` (`3/3`), `005` (`7/7`), `test_repo_completeness.py` (`17/17`) | **Passed** (`exit=0`) |
| Spec Kit & whitespace | `specify integration status` & `git diff --check` | **Passed** (`agy`, `0` modified managed files) |
| GitHub-hosted CI execution | `.github/workflows/ci.yml` on GitHub Actions | **Pending Phase G Push** (not yet executed on GitHub) |
