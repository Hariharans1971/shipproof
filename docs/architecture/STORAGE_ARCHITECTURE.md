# ShipProof — Storage Architecture

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09  
**Related ADR:** [ADR-005-private-s3-object-storage.md](../adr/ADR-005-private-s3-object-storage.md)

---

## 1. Storage Separation Principle

- **Relational Business Records → PostgreSQL (`tenant_<id>`):** Applications, requirements, findings, QA runs, passport metadata, and object ledger (`storage_objects`).
- **Large Binary Artifacts → Private S3-Compatible Object Storage:** Uploaded PRDs/SOWs, Playwright traces/videos, screenshots, SARIF/Lighthouse/axe-core raw JSON, and generated PDF Trust Evidence Passports.

---

## 2. Mandatory Controls

1. **Tenant-Scoped Storage Access:**
   - All S3 keys follow strict canonical prefixes: `tenants/{tenant_id}/apps/{app_id}/{artifact_type}/{object_uuid}/{filename}`.
   - No public bucket access (`BlockPublicAcls`, `BlockPublicPolicy` enabled).
2. **File Type & Size Validation:**
   - Allowlisted MIME types and extensions per artifact type (e.g., PDF/Markdown/JSON/PNG/ZIP); magic-byte verification on upload completion; strict per-file and per-tenant quota limits.
3. **Authorized Short-Lived Download Links:**
   - Backend verifies tenant membership + resource RBAC before issuing S3 presigned GET URLs with short TTLs (e.g., 60–300 seconds) and `Content-Disposition: attachment`.
4. **Encryption:**
   - TLS in transit; SSE-S3 or SSE-KMS encryption at rest.
5. **Retention & Deletion Policies:**
   - Each `storage_objects` row records `retention_policy` (`standard_90d`, `release_1y`, `legal_hold`) and `expires_at`. Soft-deleted or expired objects are purged from S3 and marked `purged` in PostgreSQL.
6. **Failed Upload Recovery:**
   - Two-phase upload: `pending` record created in PostgreSQL → presigned PUT issued → client/worker calls `POST /storage/complete` → backend verifies object existence, byte size, and SHA-256 checksum before marking `ready`. Unconfirmed `pending` records expire after 1 hour.
7. **Orphan Artifact Cleanup:**
   - Scheduled Celery sweep reconciles `pending`/expired DB records against S3 keys and removes unreferenced S3 objects.
8. **Storage Integrity Verification:**
   - SHA-256 checksums stored in `tenant_<id>.storage_objects` are verified before Passport bundling or evidence export to detect tampering or corruption.
