# SPEC-005: Verification Evidence (Phases A–G.1)

**Branch:** `chore/005-ci-quality-gates`
**Base Commit:** `0acd6e4` (`SPEC-004` merged via PR #8; tree matches `a212d3d`)
**Previous Commit:** `0c4c5e4` (PR targeting `develop`)
**Status:** `Phase G.1 Corrective Fix Ready` (Awaiting Product Owner commit/push authorization & hosted re-run)

---

## 1. First Hosted CI Failure & Remediation (`0c4c5e4`)

- **Observed Hosted Results:** `quality-and-tests`, `security`, `windows-compat`, and `infra-smoke` **PASSED**; `release-source-gate` **SKIPPED** (expected for `develop` PR); `governance` **FAILED** at `Run validator regression fixture suites`; `contracts-parity` **SKIPPED** (due to `governance` failure); `ci-gate` **FAILED** as designed.
- **Root Cause:** `governance` job runs only Python/`uv` (no Node.js/`pnpm` or `.venv` sync), while `scripts/test_spec_005_validators.py` executed `pnpm --filter @shipproof/contracts ...` in `test_06` (`FileNotFoundError: 'pnpm'`) and bare `lint-imports` in `test_07`.
- **Remediation:** Split `scripts/test_spec_005_validators.py` into `--mode governance` (`7/7` pure-Python suites including `test_09_governance_mode_hermetic_without_pnpm` regression test) and `--mode full` (`9/9` suites including `ruff`/`mypy`/`pytest`/`uv run --locked lint-imports`/`uv lock --check`/`pnpm` Zod contract mismatch), running `--mode governance` in `governance` and `--mode full` in `contracts-parity`.

---

## 2. Local Verification Matrix (Phase G.1)

| Check | Exact Command | Result |
| :--- | :--- | :--- |
| Governance & spec validators | `verify_governance.py`, `verify_spec_001..005.py`, `verify_repo_completeness.py` | **Passed** (`exit=0`, `357` MD files, `175` required docs) |
| Validator fixture suites | `test_validators.py` (`3/3`), `test_spec_002` (`28/28`), `003` (`18/18`), `004` (`3/3`), `test_repo_completeness.py` (`17/17`) | **Passed** (`exit=0`) |
| `SPEC-005` governance & full suites | `test_spec_005_validators.py --mode governance` (`7/7`) & `--mode full` (`9/9`) | **Passed** (`exit=0`) |
| Monorepo quality gates | `pnpm exec turbo run lint typecheck test build --force --concurrency=2` & `format:check` | **Passed** (`24/24` Turbo tasks, Prettier clean) |
| Python lock, boundaries & tests | `uv lock --check`, `uv run --locked lint-imports`, `uv run --locked pytest` | **Passed** (`2/2` contracts, `14/14` Pytest, `1` preserved Starlette warning) |
| Spec Kit & whitespace | `specify integration status` & `git diff --check` | **Passed** (`agy`, `0` modified managed files) |
| Clean Linux container repro | `docker run ... ghcr.io/astral-sh/uv:python3.13-bookworm-slim` | **Skipped Locally** (Docker Desktop daemon stopped; `governance` + `contracts-parity` pending hosted re-run) |
