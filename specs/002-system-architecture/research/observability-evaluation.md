# SPEC-002 Phase A: Observability & Operations Evaluation (Domain L)

- **Provisional Stack:** **OpenTelemetry** (`Apache-2.0`, Python `v1.46.x` + JS SDKs), **Structlog** (`MIT`/`Apache-2.0` JSON logs), **Sentry** (MIT client SDKs `@sentry/nextjs`, `sentry-sdk`), and **Prometheus + Grafana** (or OTel-compatible managed collector).
- **End-to-End Trace Propagation (`SPEC-001-NFR-010`):** Every request generates/propagates `correlation_id` + W3C `traceparent` across `Next.js → FastAPI → Celery → AI Gateway → PostgreSQL`.
- **Tenant-Safe Diagnostics & Redaction:**
  - Structured logs include `correlation_id`, `tenant_id` (UUID/slug only), `actor_id`, `domain`, and `duration_ms`.
  - **Mandatory Redaction:** Never log Bearer tokens, API keys, presigned URLs, raw customer source code, or unredacted PRD/PII payloads (`BR-008`, `BR-032`).
- **Health Checks, Alerting & Runbooks:**
  - `/health/live` (process liveness) and `/health/ready` (PostgreSQL, Valkey, object-storage reachability without leaking secrets).
  - Operator console (`/admin`, `MOD-34`) surfaces queue depth, failed tenant migrations, and error rates without granting default access to customer repos or S3 artifacts (`BR-034`).
