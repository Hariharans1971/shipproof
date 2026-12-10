# SPEC-005: Quality-Gate Matrix

| Gate Category | CI Job | Exact Command(s) | Failure Condition |
| :--- | :--- | :--- | :--- |
| **Governance & Specs** | `governance` | `verify_governance.py`, `verify_spec_001..005.py`, fixture suites | Any error, broken link, `>= 1000` line file, or skill drift |
| **Repo Completeness** | `governance` | `python scripts/verify_repo_completeness.py --mode committed --ref HEAD` | Missing/ignored required doc in committed tree |
| **Spec Kit & Git** | `governance` | `specify integration status`, `git diff --check` | Modified/missing `agy` files or whitespace errors |
| **Frontend & Shared** | `quality-and-tests` | `pnpm install --frozen-lockfile --strict-peer-dependencies`, `turbo run lint typecheck test build --force --concurrency=2`, `pnpm run format:check` | Lockfile drift, ESLint/TS/Prettier/Vitest/`next build` failure |
| **Backend & Worker** | `quality-and-tests` | `uv sync --locked --all-packages`, `ruff check`, `ruff format --check`, per-package `mypy`, `lint-imports`, `pytest`, FastAPI `/api/v1/health` | Lockfile drift, lint/type/boundary/test/health failure |
| **Cross-Language Contracts** | `contracts-parity` | `uv run --locked pytest tests/test_openapi_zod_parity.py tests/test_python_isolation.py` | OpenAPI vs. Zod schema mismatch or missing `pnpm`/wheel |
| **Infrastructure Smoke** | `infra-smoke` | `docker compose config --quiet`, `docker compose up -d --wait`, `verify_infra_smoke.py`, `docker compose down -v` | Unhealthy service, non-loopback port, auth/persistence failure |
| **Windows Compatibility** | `windows-compat` | `uv sync --locked --all-packages`, `pnpm install --frozen-lockfile`, `uv run --locked pytest`, `pnpm --filter @shipproof/contracts test` | Windows-specific regression |
