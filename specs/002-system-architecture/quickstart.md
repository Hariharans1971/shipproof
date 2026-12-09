# SPEC-002: Architecture Quickstart & Developer Workflow (Design Only)

*(No monorepo scaffold or Docker Compose exists yet; these are the architectural targets for `SPEC-003`–`SPEC-005`.)*

## 1. Planned Monorepo Commands (`SPEC-003`+)

- **JS/TS (`pnpm` + `Turborepo`):** `pnpm install`, `pnpm dev`, `pnpm build`, `pnpm lint`, `pnpm typecheck`, `pnpm test` (`Vitest`).
- **Python (`uv`):** `uv sync --frozen`, `uv run ruff check .`, `uv run mypy apps/api apps/worker`, `uv run pytest`.
- **Governance & Spec Validators (Active Now):**
  - `python scripts/verify_governance.py`
  - `python scripts/verify_spec_001.py`
  - `python scripts/verify_spec_002.py`
  - `python scripts/test_validators.py`
  - `specify integration status`

## 2. Planned Local Infrastructure (`SPEC-004`)

- **Windows Developer Note:** Celery `prefork` workers do not run natively on Windows; `docker compose up` runs **PostgreSQL 16+**, **Valkey**, **SeaweedFS**, and isolated **Linux Celery/Playwright** worker containers.
- **Deterministic AI Mocks:** Local dev and CI default to deterministic `MockAIProvider` fixtures (`SPEC-020`) so zero paid LLM calls are required for standard tests.
