# ADR-005: Private S3-Compatible Object Storage with PostgreSQL Metadata Ledger

- **Status:** Proposed (Pending SPEC-002 Validation)
- **Date:** 2026-12-09
- **Deciders:** Principal Software Architect, Application Security Architect

## Context

ShipProof generates large binary artifacts (PRDs, screenshots, Playwright traces, SARIF bundles, PDF Trust Evidence Passports) that should not bloat PostgreSQL.

## Decision

Store all binary artifacts in **private S3-compatible object storage** under tenant-scoped prefixes (`tenants/<tenant_id>/apps/<app_id>/...`), while storing object keys, ownership, MIME types, byte sizes, SHA-256 checksums, and retention states in PostgreSQL (`tenant_<id>.storage_objects`). Access is granted exclusively via authorized, short-lived presigned URLs.

## Consequences

- **Positive:** Scalable, cost-effective storage; strong integrity verification and orphan cleanup; cloud-portable (AWS S3, Cloudflare R2, SeaweedFS/RustFS for local/self-hosted; avoid archived MinIO Community).
- **Negative:** Requires two-phase upload/confirmation state machine and background orphan/retention reconciliation jobs.
