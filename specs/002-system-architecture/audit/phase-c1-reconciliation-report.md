# SPEC-002 Phase C.1: Final Architecture Reconciliation & Ratification Readiness Report

- **Date:** `2026-12-09`
- **Branch / HEAD:** `docs/002-system-architecture` / `7af7478` (`v0.1.0` unreleased)
- **Status:** **`Phase C.1 Complete — Ready for Phase D Human Review & Explicit ADR Ratification`**

## 1. Canonical Roadmap & `AUD-001` Resolution

- **Historical Drift Check (`d4db89c` → `fe0206b`):** Stage 01 (`d4db89c`, `PRODUCT_ROADMAP.md`) only assigned `SPEC-000`–`SPEC-005` IDs. The full 70-spec register (`SPEC-000`–`SPEC-069`) was created and ratified in `SPEC-000` (`fe0206b`, PR #1 into `develop`) in `docs/releases/SPECIFICATION_REGISTER.md`.
- **Reconciliation Result:** The candidate ownership list in Phase C.1 §2 reflects an unratified/alternate numbering scheme; `SPEC-002` Phase B/C documents already match `SPECIFICATION_REGISTER.md` (`SPEC-014` Dashboard, `SPEC-015` Worker/Adapters, `SPEC-017` Discovery, `SPEC-018` Trust Map, `SPEC-019` Assurance Graph, `SPEC-020` AI Gateway, `SPEC-021` Requirements, `SPEC-023` Promise-to-Product, `SPEC-026`/`027` Security, `SPEC-029` Functional QA, `SPEC-032` AI Guidance, `SPEC-033` Retest/Readiness, `SPEC-034`/`040` Passports, `SPEC-037` Test Packs, `SPEC-041` Client Acceptance, `SPEC-042` Handover, `SPEC-043` Accessibility, `SPEC-044`/`066` Performance, `SPEC-050` AI Gov, `SPEC-051` AI Eval, `SPEC-052` Privacy, `SPEC-053`/`061` Compliance, `SPEC-056` Billing, `SPEC-057` Metering, `SPEC-059` Enterprise SSO/SCIM, `SPEC-065` Backup/DR, `SPEC-068` Prod Deploy, `SPEC-069` v1.0.0 GA).
- **`AUD-001` Status:** **Verified** (confirmed against `SPECIFICATION_REGISTER.md` + `d4db89c`/`fe0206b` Git history).

## 2. Tenancy, Object Storage & AI Gateway Clarifications

- **Tenancy (`DEC-02`, `ADR-002` Proposed):** Clarified `shipproof_app` shared DML role residual risk, joint DB (`SET LOCAL search_path`) + app (`policies.py`) enforcement, `shipproof_migrator` separation, `tenant:{id}:` Valkey keys, `tenants/{id}/` S3 prefixes, and deferred `SPEC-006`/`007`/`009`/`010` cross-tenant negative tests.
- **Object Storage (`DEC-04`/`05`, `ADR-005` Proposed):** Added 11-capability matrix across `SeaweedFS` (local), `Cloudflare R2` (prod candidate), and `AWS S3` (prod candidate); distinguished generic S3 compatibility from provider-specific `legal_hold`/Object Lock and KMS/residency guarantees.
- **AI Gateway (`DEC-07`, `ADR-004` Proposed):** Retained thin `HTTPX` adapters + Pydantic v2, mandatory endpoint privacy/ZDR allowlists (fail closed), deterministic local mocks, and `SPEC-020` ownership.

## 3. Validator & Fixture Enhancements

- Upgraded `scripts/verify_spec_002.py` with canonical ownership checks (`SPEC-007`, `010`, `015`, `020`, `056`, `065`, `MOD-26`, `MOD-33`) alongside version parity.
- Expanded `scripts/test_spec_002_validators.py` from `21` to **`26` controlled fixture tests** (`1` positive control + `25` negative fixtures, including `21_wrong_ai_gateway_spec`, `22_wrong_billing_spec`, `23_wrong_backup_spec`, `24_wrong_worker_spec`, `25_wrong_release_version_ownership`).
- **Manual Semantic Review Boundary:** Architectural trade-offs, legal/privacy sufficiency, and vendor pricing assumptions still require human review.

## 4. Deferred Runtime Verification Ownership

- Mermaid visual rendering (`SPEC-002` `AUD-007` pending `mmdc`); lockfile/CI (`SPEC-003`–`005`); Docker Compose (`SPEC-004`); PostgreSQL isolation & schema fleet benchmarks (`SPEC-006`/`007`/`066`); Clerk JWKS & RBAC (`SPEC-008`/`009`); S3 provider compatibility (`SPEC-010`/`064`); Celery/Valkey reliability (`SPEC-015`); Assurance Graph CTE perf (`SPEC-019`/`066`); AI endpoint ZDR (`SPEC-020`/`050`); Backup restoration (`SPEC-065`); Production deploy (`SPEC-068`); `INC-001` release-tree verification (`SPEC-069`).
