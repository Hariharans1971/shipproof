# Component Architecture (Diagram 3)

**Requirements:** `SPEC-002-AR-001`, `SPEC-002-AR-007`, `SPEC-002-AR-018`, `SPEC-002-AR-021`

```mermaid
flowchart LR
    Router["FastAPI Routers (/api/v1)"] --> Auth["AuthProvider + JWT Verifier"]
    Router --> Policies["Domain policies.py (11-Role RBAC)"]
    Router --> Services["Domain Services (35 Modules)"]
    Services --> Repos["Domain Repositories (TenantContext)"]
    Services --> Graph["Assurance Graph Engine (PG CTEs)"]
    Services --> AIGW["Internal ai_gateway (HTTPX + ZDR)"]
    Services --> StorageAdapter["ObjectStorageAdapter (boto3)"]
    Services --> Queue["Celery Task Publisher (Idempotent)"]
    Repos --> PG[("PostgreSQL")]
    StorageAdapter --> S3[("SeaweedFS / R2 / S3")]
    Queue --> Valkey[("Valkey")]
```

- **Core Invariant:** Domain `service.py` never imports HTTP `Request` objects or vendor SDKs directly; all external providers sit behind internal domain interfaces.
