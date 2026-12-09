# SPEC-002 Phase A: Testing & Quality Engineering Evaluation (Domain K)

- **Backend & Python Quality:** **Pytest** (`MIT`, `pytest-asyncio`), **Ruff** (`MIT`), **mypy** (`MIT` strict), `import-linter` (domain boundary check for `SPEC-001-NFR-009`), and `pip-audit` (`Apache-2.0`).
- **Frontend & E2E Quality:** **Vitest** (`MIT`) + React Testing Library (explicit container dims for `@xyflow/react`), **ESLint** + **Prettier**, **tsc --noEmit**, **Playwright** (`Apache-2.0`) with `@clerk/testing` (`MIT`), **`axe-core`** (`MPL-2.0`, WCAG 2.1/2.2 AA), and **Lighthouse** (`Apache-2.0`).
- **Mandatory Test Suites (`Constitution Principle 19`):**
  1. **Cross-Tenant Isolation Suite:** Tenant A vs. Tenant B API, worker, storage, and `search_path` tests asserting `403`/`404` and `0` leaked rows.
  2. **RBAC Matrix Suite:** Parametrized tests across all `11` conceptual roles and `Client Reviewer` / `Platform Admin` boundaries.
  3. **Migration Round-Trip Suite:** Disposable PostgreSQL container running Alembic `upgrade` / `downgrade` across `platform` and `tenant_<id>` schemas.
  4. **Contract & AI Mock Suite:** OpenAPI/Pydantic/Zod contract parity + deterministic mocked AI Gateway tests (including fail-closed ZDR and prompt-injection fixtures).
  5. **SSRF, Upload & Governance Suite:** SSRF target rejection (`169.254.169.254`, RFC1918), checksum mismatch rejection, `verify_governance.py`, `verify_spec_001.py`, and `test_validators.py`.
