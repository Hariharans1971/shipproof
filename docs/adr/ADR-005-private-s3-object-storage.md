# ADR-005: Private S3-Compatible Object Storage with PostgreSQL Metadata Ledger

- **Status:** Accepted (Conditional — Production Provider Deferred) — `DEC-04` Local SeaweedFS Accepted (Conditional); `DEC-05` Production Vendor Deferred (`Cloudflare R2` vs. `AWS S3`); `DEC-09` Tamper-Evident Passport Accepted (`SPEC-002` Phase D, Product Owner Authorization `2026-12-09`)
- **Note:** MinIO Community (`AGPLv3`) is excluded (archived upstream 2026); SeaweedFS (`Apache-2.0`, RustFS fallback) is conditional on `SPEC-004`/`010` S3/presigned/SHA-256 tests. Production vendor selection remains deferred until security, `legal_hold`, residency, and recovery requirements are verified.
- **Date:** 2026-12-09
- **Deciders:** Principal Software Architect, Application Security Architect

## Context

ShipProof generates large binary artifacts (PRDs, screenshots, Playwright traces, SARIF bundles, PDF Trust Evidence Passports) that should not bloat PostgreSQL.

## Decision

Store all binary artifacts in **private S3-compatible object storage** under tenant-scoped prefixes (`tenants/<tenant_id>/apps/<app_id>/...`), while storing object keys, ownership, MIME types, byte sizes, SHA-256 checksums, and retention states in PostgreSQL (`tenant_<id>.storage_objects`). Access is granted exclusively via authorized, short-lived presigned URLs.

## Consequences

- **Positive:** Scalable, cost-effective storage; strong integrity verification and orphan cleanup; cloud-portable (AWS S3, Cloudflare R2, SeaweedFS/RustFS for local/self-hosted; avoid archived MinIO Community).
- **Negative:** Requires two-phase upload/confirmation state machine and background orphan/retention reconciliation jobs.
