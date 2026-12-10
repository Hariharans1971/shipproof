# SPEC-003 Phase C: Correction Log

| ID | Finding | Files Updated | Summary of Change |
| :--- | :--- | :--- | :--- |
| `COR-003-01` | `FIND-003-01` | `tasks.md`, `plan.md`, `requirement-task-matrix.md` | Reordered operational sequence: `T01`–`T04` (manifests) -> `T05` (initial `pnpm install` + `uv lock` + `uv sync --locked`) -> `T06`–`T11` (source code) -> `T12` (tests) -> `T13` (reconcile/audit) -> `T14`–`T16`. |
| `COR-003-02` | `FIND-003-02` | `python-package-layout.md`, `plan.md`, `tasks.md` | Added exact Hatchling `pyproject.toml` `sources` config and 16-point Phase E/F editable, wheel, ZIP, clean-venv, and out-of-repo verification plan. |
| `COR-003-03` | `FIND-003-03`, `04` | `toolchain-baseline.md`, `task-runner-contract.md`, `verification-matrix.md` | Replaced `uv sync --frozen`/`uv run --frozen` with `uv lock --check` + `uv sync --locked` + `uv run --locked`; declared `pip-audit` in root dev deps; clarified `3.13.17+` / `uv python install`. |
| `COR-003-04` | `FIND-003-05` | `verify_repo_completeness.py`, `test_repo_completeness.py` | Activated ref-aware `SPEC-003` required-document inventory (`29` files) + `6` new controlled fixtures (`test_11`–`test_16`). |
| `COR-003-05` | `FIND-003-06` | `tasks.md`, `quickstart.md` | Eliminated semicolon-chained multi-gate commands in favor of separate fail-fast commands for PS 5.1 safety. |
| `COR-003-06` | `FIND-003-08` | `verify_spec_003.py`, `test_spec_003_validators.py` | Expanded structural checks (operational prereqs, self-deps, downstream ownership, lifecycle status) and added `10` new controlled fixtures (`15` total). |
| `COR-003-07` | `FIND-003-09` | `task-runner-contract.md`, `task-dependency-graph.md`, `tasks.md` | Replaced `../../` with `$TURBO_DEFAULT$` + `$TURBO_ROOT$/pyproject.toml` + `$TURBO_ROOT$/uv.lock` and explicit `env` / `build` inputs. |
| `COR-003-08` | `FIND-003-10` | `frontend-foundation.md`, `tasks.md` | Added `@types/{react,react-dom,node}`, `jsdom`, `@vitejs/plugin-react` devDeps and Tailwind v4 `@source` directive for `packages/ui`. |
| `COR-003-09` | `FIND-003-11` | `error-contract.md`, `health-api.md`, `tasks.md` | Added `X-Correlation-ID` regex (`^[A-Za-z0-9._-]{1,64}$`), `structlog` secret redaction, and executable OpenAPI-to-Zod parity test. |
| `COR-003-10` | `FIND-003-12` | `acceptance-criteria.md`, `walking-skeleton.md` | Added exact ports (`:8000`, `:3000`), readiness timeouts, and test-owned PID cleanup guardrails. |
