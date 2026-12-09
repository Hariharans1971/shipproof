# SPEC-002 Phase A.1: Worker & Queue Validation (Celery + Valkey)

**Provisional Stack:** **Celery 5.x** (`BSD-3-Clause`) + **Valkey** (`BSD-3-Clause`, Linux Foundation).
**Delivery Guarantee:** **At-least-once** execution paired with application-level idempotency keys. **ShipProof does not promise exactly-once execution** across distributed workers without transactional outbox/dedup guarantees.

## 1. Compatibility & Operational Semantics

| Dimension | Validated Design & Constraints |
| :--- | :--- |
| **Broker & Result Backend** | Valkey is wire-compatible with Redis 7.2 (`redis-py` / `kombu` transport). Store durable job state/results in PostgreSQL (`tenant_<id>.jobs`) rather than relying solely on volatile Valkey result keys. |
| **Job Ownership & Tenant Validation** | Every task payload carries `(tenant_id, actor_id, job_id, correlation_id, idempotency_key)`. Base task verifies `tenant_id` is `active` before binding `TenantContext`. |
| **Idempotency & Retries** | Exponential backoff with jitter (`acks_late=True`) for transient failures; idempotency keys prevent duplicate findings, notifications, or billing charges (`SPEC-001-NFR-002`). |
| **Cancellation & Failure Recovery** | Cooperative cancellation flags in PostgreSQL/Valkey; worker crash/OOM transitions orphaned `running` jobs via heartbeat timeout to `Inconclusive`/`Failed` (`SPEC-001-AC-016`). |
| **Queue Isolation** | Separate queues (`default`, `discovery_static`, `qa_sandbox`, `ai_gateway`) with per-tenant concurrency caps and network egress firewalls on `qa_sandbox` (`BR-005`). |
| **Windows vs. Linux Docker** | Celery `prefork` is unsupported natively on Windows; local development runs workers inside Linux Docker containers (`SPEC-004`). |
