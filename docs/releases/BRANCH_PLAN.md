# ShipProof — Git Governance & Branch-Per-Module Plan

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## 1. Git Branching Model

- **`main`**: Production-ready releases only; tagged (`v0.1.0`, `v0.2.0`, etc.).
- **`develop`**: Integration branch for verified features targeting the next milestone.
- **Short-lived working branches** (created **only** when their work begins):
  - `feat/<module-or-scope>`
  - `fix/<scope>`
  - `refactor/<scope>`
  - `docs/<scope>`
  - `test/<scope>`
  - `chore/<scope>`
  - `release/<version>`
  - `hotfix/<version>`

**Rules:** Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, `test:`, `refactor:`), PR reviews + CI checks required, no force-push or destructive Git operations, no merge/push/deploy without explicit authorization.

---

## 2. Specification-Driven Development & Branch-Per-Module Roadmap (`v0.1.0` – `v1.0.0`)

*(Proposed reconciliation: maps the `SPEC-000`–`SPEC-005+` SDD sequence and the 69 implementation stages onto short-lived branches created only when work begins.)*

### Pre-Code Specifications (`SPEC-000` – `SPEC-002`)
1. `docs/spec-000-constitution` — `SPEC-000`: Project Constitution and Engineering Governance.
2. `docs/spec-001-product-requirements` — `SPEC-001`: Formalize existing product research and requirements.
3. `docs/spec-002-system-architecture` — `SPEC-002`: System Architecture (validates ADRs 001–005).

### `v0.1.0` — Foundation & Platform Core (`SPEC-003` – `SPEC-005` + Core Modules)
4. `chore/spec-003-monorepo-foundation` — `SPEC-003`: Turborepo, pnpm, `apps/web`, `apps/api`, `apps/worker` layout.
5. `chore/spec-004-local-docker-infra` — `SPEC-004`: Docker Compose (PostgreSQL, Valkey, SeaweedFS/RustFS).
6. `chore/spec-005-ci-quality-gates` — `SPEC-005`: GitHub Actions, Ruff, mypy, Pytest, Vitest, file-size & link checks.
7. `feat/003-multi-tenant-db` — PostgreSQL `platform` + `tenant_<id>` schema engine, Alembic dual-tree migrations, isolation tests.
8. `feat/004-auth-rbac` — Clerk JWT verification, `platform.users`/`memberships`, server-side `policies.py`, audit logs.
9. `feat/005-object-storage` — Private S3 service, `storage_objects` ledger, presigned URLs, integrity & orphan cleanup.
10. `feat/006-application-registry` — Application CRUD, target ownership attestation, environment metadata.
11. `release/0.1.0` — Integration verification, changelog, tag `v0.1.0`.

### `v0.2.0` — Discovery, Trust Map & Requirements
7. `feat/007-discovery-profiler` — GitHub App / repo ingestion, stack/route/dependency profiling.
8. `feat/008-trust-map-graph` — React Flow Trust Map UI + PostgreSQL Assurance Graph v1.
9. `feat/009-requirements-promise` — Untrusted PRD/SOW extraction, Promise-to-Product mapping, Missing Feature Detection.
10. `release/0.2.0` — Tag `v0.2.0`.

### `v0.3.0` — MVP Assurance & Passport
11. `feat/010-defensive-security-quality` — `pip-audit`, OSSF Scorecard/SARIF import, static quality & ASVS baseline.
12. `feat/011-qa-automation-manual` — Sandboxed Playwright functional QA + Guided Manual QA checklists.
13. `feat/012-unified-findings-ai` — Unified Findings inbox + ZDR AI-assisted explanations.
14. `feat/013-release-passport-v1` — Release-Readiness Gate + Trust Evidence Passport v1 (JSON/PDF).
15. `release/0.3.0` — MVP release tag `v0.3.0`.

### `v0.4.0` – `v1.0.0` — Pilot, Beta & GA Branches
- `v0.4.0`: `feat/014-digital-twin`, `feat/015-modular-test-packs`, `feat/016-change-impact-regression`, `release/0.4.0`
- `v0.5.0`: `feat/017-client-acceptance-handover`, `feat/018-accessibility-performance`, `release/0.5.0`
- `v0.6.0`: `feat/019-safe-fix-sandbox`, `feat/020-continuous-monitoring`, `release/0.6.0`
- `v0.7.0`: `feat/021-ai-governance-evals`, `feat/022-compliance-evidence`, `release/0.7.0`
- `v0.8.0`: `feat/023-billing-usage`, `feat/024-enterprise-admin`, `release/0.8.0`
- `v0.9.0`–`v1.0.0`: `feat/025-cost-intelligence`, `chore/026-ga-hardening`, `release/1.0.0`
