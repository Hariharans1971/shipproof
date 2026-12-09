# Container Architecture (Diagram 2)

**Requirements:** `SPEC-002-AR-001`, `SPEC-002-AR-003`, `SPEC-002-AR-005`, `SPEC-002-AR-009`, `SPEC-002-AR-010`

```mermaid
flowchart TB
    Browser["Browser / CI Webhook"] --> Web["apps/web (Next.js App Router)"]
    Web -->|"Bearer JWT + /api/v1"| API["apps/api (FastAPI Modular Monolith)"]
    Browser -->|"/api/v1 (CI/Webhooks)"| API
    API -->|"SET LOCAL search_path"| PG[("PostgreSQL 16+ (platform + tenant_<id>)")]
    API -->|"Enqueue / Rate Limit"| Valkey[("Valkey (BSD-3-Clause)")]
    API -->|"Presigned URLs + Metadata"| Storage[("Private Object Storage (SeaweedFS / R2 / S3)")]
    Valkey --> Worker["apps/worker (Celery Linux Containers)"]
    Worker -->|"TenantContext Session"| PG
    Worker -->|"Upload Artifacts (SHA-256)"| Storage
    Worker -->|"Isolated Egress-Filtered Sandbox"| Runners["Playwright / axe-core / Lighthouse / SAST"]
    API -->|"OTel + JSON Logs"| Obs["OpenTelemetry / Sentry / Prometheus"]
    Worker -->|"OTel + JSON Logs"| Obs
```

- **No Undocumented Services:** Every container maps directly to `ADR-001`–`ADR-005` and Phase A.1 evaluations.
