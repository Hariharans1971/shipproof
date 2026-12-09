# Background Jobs & Worker Architecture (Diagram 9)

**Requirements:** `SPEC-002-AR-010` | **Stack:** Celery 5.x + Valkey (`BSD-3-Clause`)

```mermaid
stateDiagram-v2
    [*] --> Queued: API inserts PG job + enqueues Celery task
    Queued --> Running: Worker validates active tenant_id & binds TenantContext
    Running --> Succeeded: Idempotent write + SHA-256 artifacts
    Running --> RetryWait: Transient error (exponential backoff + jitter)
    RetryWait --> Running: Retry (max_retries)
    RetryWait --> Failed_DLQ: Max retries exceeded (sanitized error)
    Running --> Inconclusive: Target unreachable / timeout / worker crash heartbeat
    Queued --> Cancelled: User cancellation token
    Running --> Cancelled: Cooperative cancellation check
```

- **Queue Categories:** `default` (notifications/exports), `discovery_static` (AST/SAST/SCA), `qa_sandbox` (isolated Playwright/Lighthouse/axe-core with SSRF egress blocks), `ai_gateway` (ZDR LLM tasks).
- **Safety & Delivery:** JSON serialization only (no `pickle`); **at-least-once** delivery + PostgreSQL `idempotency_key` deduplication. Local Windows dev runs workers in Linux Docker containers (`SPEC-004`).
