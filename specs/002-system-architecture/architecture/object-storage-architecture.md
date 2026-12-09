# Private Object Storage Architecture (Diagram 8)

**Requirements:** `SPEC-002-AR-009`, `SPEC-002-AR-019` | **Related ADR:** `ADR-005` (`Proposed`)

```mermaid
sequenceDiagram
    participant C as Client / Worker
    participant A as apps/api (RBAC + Ledger)
    participant PG as PostgreSQL (storage_objects)
    participant S3 as SeaweedFS (Local) / R2 or S3 (Prod)

    C->>A: 1. Request Upload (filename, mime, byte_size, sha256)
    A->>A: Enforce policies.py, size/MIME allowlist, tier quota
    A->>PG: Insert storage_objects (status = pending, TTL)
    A-->>C: Short-lived Presigned PUT URL + object_key
    C->>S3: 2. Direct PUT to private tenant prefix
    C->>A: 3. Finalize Upload
    A->>S3: Verify object exists, magic bytes & SHA-256
    A->>PG: Transition status = ready (or reject & delete)
    Note over A,S3: Downloads issue short-lived Presigned GET URLs + Audit Log
```

## 1. Provider Capability Matrix (Generic S3 vs. Provider-Specific)

*(No production storage provider is approved until mandatory product capabilities have a verified implementation path in `SPEC-010`/`SPEC-064`.)*

| Capability | SeaweedFS (Local Candidate) | Cloudflare R2 (Prod Candidate) | AWS S3 (Prod Candidate) |
| :--- | :--- | :--- | :--- |
| **Private Buckets** | Private by default (local Docker) | Private by default | Private by default (Block Public Access) |
| **Presigned Upload / Download** | S3 v4 presigned PUT/GET | S3 v4 presigned PUT/GET | Canonical S3 v4 presigned PUT/GET |
| **Checksums & Multipart** | S3 multipart + ETag/SHA-256 | S3 multipart + SHA-256 | Full S3 multipart + native SHA-256 |
| **Encryption** | SSE-S3 / local volume | Managed AES-256 SSE | SSE-S3 & customer-managed KMS |
| **Versioning** | Supported (Filer/S3) | Supported (bucket versioning) | Mature native versioning |
| **Retention & Legal Hold** | Enforced via PG `storage_objects` gate | Enforced via PG gate (R2 Object Lock limited) | Native Object Lock (WORM + Legal Hold) |
| **Regional Residency** | Local / self-hosted region | Jurisdictional restrictions (EU/US) | Exact AWS region + KMS pinning |
| **Backup & Restoration** | Volume/filer backup | Cross-bucket replication / snapshots | Cross-Region Replication (CRR) + Glacier |

- **Key Namespace:** `tenants/{tenant_id}/apps/{app_id}/{artifact_type}/{object_uuid}/{filename}` in **private buckets only**; structured metadata stays in PostgreSQL.
