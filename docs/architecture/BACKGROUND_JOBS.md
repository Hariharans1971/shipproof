# ShipProof — Background Jobs & Sandbox Execution

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## 1. Worker Architecture (`apps/worker`)

- **Broker & Backend:** Redis / Valkey + Celery.
- **Queue Separation:**
  - `q_default`: Notifications, webhook processing, lightweight metadata sync.
  - `q_analysis`: Repo profiling, dependency/static scans, requirement extraction, AI explanations.
  - `q_qa_sandbox`: Isolated Playwright browser/API test runners (`axe-core`, `Lighthouse` in Pilot).
  - `q_maintenance`: Orphan S3 cleanup, retention purges, schema migration sweeps.

---

## 2. Tenant-Aware & Idempotent Job Contract

Every Celery task must:
1. Receive `tenant_id`, `correlation_id` (OTel trace context), and `idempotency_key`.
2. Validate `tenant_id` is `active` in `platform.tenants` before binding the SQLAlchemy `tenant_<id>` schema.
3. Enforce strict wall-clock timeouts (`soft_time_limit` / `time_limit`), memory limits, and concurrency caps per tenant tier.
4. Execute Playwright and static scanners inside ephemeral, non-privileged containers with no access to host credentials, internal VPC metadata endpoints (`169.254.169.254` blocked), or other tenants' storage.
