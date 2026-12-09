# Observability, Monitoring & Reliability Architecture (Diagram 15)

**Requirements:** `SPEC-002-AR-004`, `SPEC-002-AR-013` | **Modules:** `MOD-24`, `MOD-32`, `MOD-34`

```mermaid
flowchart LR
    Web["apps/web"] -->|"traceparent + correlation_id"| API["apps/api (FastAPI + Structlog)"]
    API -->|"traceparent"| Worker["apps/worker (Celery)"]
    API --> OTel["OpenTelemetry Collector"]
    Worker --> OTel
    OTel --> Metrics["Prometheus / Grafana (SLIs & Queue Depth)"]
    OTel --> Errors["Sentry (MIT SDKs, Redacted)"]
    API --> Audit["Immutable Audit Log (PG)"]
    Worker --> Mon["Continuous Monitor (MOD-24, Attested Only)"]
```

- **Telemetry & Redaction:** Every request/task carries `correlation_id`, `tenant_id` (UUID/slug), and `actor_id`. Log processors strip Bearer tokens, API keys, presigned URLs, and raw code/PII.
- **Health & Proposed SLOs:** `/health/live` and `/health/ready` probes; proposed availability targets (`>= 99.5%` Beta, `>= 99.9%` GA per `SPEC-001-NFR-003`) are provisional targets, not measured production SLAs.
