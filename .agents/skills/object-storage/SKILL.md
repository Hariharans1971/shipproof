---
name: object-storage
description: Implement private S3-compatible artifact storage, two-phase uploads, presigned URLs, and integrity checks.
---

# Object Storage Skill

## Rules
1. Use tenant-scoped prefixes: `tenants/{tenant_id}/apps/{app_id}/{artifact_type}/{object_uuid}/{filename}`.
2. Keep S3 buckets strictly private; issue short-lived presigned GET URLs only after server-side RBAC verification.
3. Store metadata, MIME type, size, SHA-256 checksum, and retention state in `tenant_<id>.storage_objects`.
4. Implement two-phase upload (`pending` -> `ready` after checksum/existence check) and orphan cleanup jobs.
