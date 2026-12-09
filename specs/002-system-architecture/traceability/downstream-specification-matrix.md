# Downstream Specification Architecture Mapping (`SPEC-003` – `SPEC-069`)

Preserves all `SPEC-003`–`SPEC-069` IDs, exact branches, and target versions from `SPECIFICATION_REGISTER.md`.

| Spec Range | Target Version | Owned Architecture Components & Responsibilities | Required Prereqs | Deferred Runtime Validation |
| :--- | :--- | :--- | :--- | :--- |
| `SPEC-003` | `v0.1.0` | Turborepo + pnpm + `uv` monorepo (`apps/*`, `packages/*`), ESLint/TS/Ruff/mypy | `SPEC-002` | Lockfile install, `turbo build`, `uv sync`, `999`-line gate |
| `SPEC-004` | `v0.1.0` | Local Docker Compose (PostgreSQL 16+, Valkey, SeaweedFS, Linux Playwright worker) | `SPEC-003` | `docker compose up` healthchecks & SeaweedFS S3 smoke |
| `SPEC-005` | `v0.1.0` | GitHub Actions CI gates, `import-linter`, `pip-audit`/`pnpm audit`, `INC-001` release gate | `SPEC-004` | Full CI dry-run pass |
| `SPEC-006` | `v0.1.0` | SQLAlchemy `AsyncEngine`, `platform` schema, dual Alembic trees, `shipproof_migrator`/`app` | `SPEC-005` | Alembic `upgrade`/`downgrade` round-trips |
| `SPEC-007` | `v0.1.0` | `tenant_<id>` provisioner, `SET LOCAL search_path`, `TenantContext`, fleet migration | `SPEC-006` | Tenant A vs B isolation suite & `100/500/2000` benchmarks |
| `SPEC-008` | `v0.1.0` | `AuthProvider` (Clerk JWKS verifier), `accounts` (`MOD-01`), session revocation (`BR-002`) | `SPEC-007` | `pytest` JWT tests + `@clerk/testing` E2E |
| `SPEC-009` | `v0.1.0` | `policies.py` 11-role RBAC matrix (`MOD-02`, `MOD-35`), immutable audit logs | `SPEC-008` | Parametrized `pytest` RBAC matrix |
| `SPEC-010` | `v0.1.0` | `ObjectStorageAdapter` (`boto3`), `storage_objects`, 2-phase upload, presigned URLs | `SPEC-009` | SeaweedFS integration, SHA-256 mismatch, cross-tenant `403` |
| `SPEC-011`–`015` | `v0.1.0` | Accounts UI, Workspaces UI, `packages/ui` design system, Projects/SSRF (`MOD-03`), Celery+Valkey+OTel+Notifications (`MOD-30`/`32`) | `SPEC-008`–`010` | Playwright E2E, `axe-core`, SSRF `422`, OTel span propagation |
| `SPEC-016`–`025` | `v0.2.0` | GitHub App (`MOD-30`), Discovery (`MOD-04`), Trust Map (`MOD-05`), Relational Assurance Graph, `ai_gateway` (`MOD-26`), Requirements (`MOD-11`), Promise-to-Product (`MOD-12`), Reports (`MOD-31`), Email/Webhooks (`MOD-32`) | `SPEC-014`, `015` | Fixture repo discovery, fail-closed ZDR, prompt-injection tests, `< 300ms` graph read |
| `SPEC-026`–`035` | `v0.3.0` | Defensive Security (`MOD-06`), Deps/License (`MOD-06`), Quality (`MOD-07`), Functional QA (`MOD-08`), Manual QA (`MOD-09`), Findings (`MOD-13`), AI Guidance (`MOD-14`), Basic Retest & Readiness (`MOD-16`/`18`), Passport v1 (`MOD-19`), Staging Deploy | `SPEC-016`–`025` | SARIF/CVE fixtures, sandboxed Playwright, `MOD-16` retest, Passport checksum, Staging deploy |
| `SPEC-036`–`039` | `v0.4.0` | Digital Twin v2 (`MOD-05`), Modular Test Packs (`MOD-10`), Change Intelligence (`MOD-17`), Regression (`MOD-16`) | `SPEC-033`–`035` | Drift detection, pack isolation, PR blast-radius `Stale` tests |
| `SPEC-040`–`046` | `v0.5.0` | Signed Passport v2 (`MOD-19`), Client Acceptance (`MOD-20`), Handover (`MOD-21`), `axe-core` (`MOD-22`), Lighthouse (`MOD-23`), CI Release Gates (`MOD-30`), Pilot Hardening | `SPEC-034`, `039` | Cryptographic signing, `Client Reviewer` RBAC (`BR-004`), `axe-core` AA, Lighthouse budgets |
| `SPEC-047`–`049` | `v0.6.0` | Safe Fix Sandbox (`MOD-15`), Automated Sandbox Verify (`MOD-16`), Continuous Monitoring (`MOD-24`) | `SPEC-039`, `045` | Sandbox branch isolation, `BR-017` gate, scheduled Beat monitors |
| `SPEC-050`–`054` | `v0.7.0` | AI Governance Ledger (`MOD-26`), AI Evals (`MOD-27`), Privacy Readiness (`MOD-28`), ASVS/GDPR Compliance (`MOD-29`), Integrations Hub (`MOD-30`) | `SPEC-020`, `045` | Provenance ledger, deterministic evals, stale→reverify (`BR-029`) |
| `SPEC-055`–`059` | `v0.8.0` | Executive Reporting (`MOD-31`), Billing Adapter (`MOD-33`), Usage Metering (`MOD-33`), Platform Admin (`MOD-34`), SSO/SCIM (`MOD-35`) | `SPEC-009`, `054` | Webhook idempotency, `80%`/`100%` quota (`BR-033`), `BR-034` admin isolation, SCIM revoke (`BR-035`) |
| `SPEC-060`–`067` | `v0.9.0` | Cost Intel (`MOD-25`), SOC2/ISO (`MOD-29`), Dedicated-DB (`MOD-35`), Custom Policy, Residency, Backup/DR Drills, Scale Benchmarks, External Security Review | `SPEC-055`–`059` | Dedicated DB routing, region pinning, PITR restore drill, `100/500/2000` schema benchmarks |
| `SPEC-068`–`069` | `v1.0.0` | Initial/Enterprise Production Deployment (`apps/*` + Managed PG/Valkey/R2/S3), GA Docs, Runbooks & `v1.0.0` Release (`INC-001` pre-`main` checks) | `SPEC-065`–`067` | Release-tree diff vs. `main`, zero file omissions, human release approval |
