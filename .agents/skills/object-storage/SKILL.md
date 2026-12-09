---
name: object-storage
description: Implement private S3-compatible artifact storage, two-phase uploads, presigned URLs, and integrity checks.
---

# Object Storage

## 1. Purpose
Manage private, tenant-scoped S3-compatible artifact storage backed by a PostgreSQL metadata and SHA-256 integrity ledger.

## 2. Inputs
- Approved `SPEC-010`, artifact MIME/size allowlists, retention policies.

## 3. Prerequisites
- `SPEC-004` (Docker S3 service), `SPEC-006`, `SPEC-007`, `SPEC-009`.

## 4. Applicable Specifications
- `SPEC-010`, `SPEC-029`, `SPEC-030`, `SPEC-034`, `SPEC-040`, `SPEC-064`

## 5. Workflow
1. Enforce tenant-scoped keys: `tenants/{tenant_id}/apps/{app_id}/{artifact_type}/{object_uuid}/{filename}`.
2. Implement two-phase upload (`pending` → `ready` after existence, MIME/magic-byte, and SHA-256 verification).
3. Issue short-lived presigned GET URLs only after server-side RBAC checks.
4. Run scheduled orphan cleanup and retention purge jobs.

## 6. Restrictions
- Never expose public S3 buckets; never adopt archived MinIO Community for new deployments.

## 7. Expected Outputs
- S3 adapter, `storage_objects` repository/service, and cleanup Celery tasks.

## 8. Verification Requirements
- Integration tests against local SeaweedFS/RustFS verifying presigned URLs, checksums, and cross-tenant denial.

## 9. Failure Handling
- Expire unconfirmed `pending` records after 1 hour and log integrity mismatches as security alerts.
