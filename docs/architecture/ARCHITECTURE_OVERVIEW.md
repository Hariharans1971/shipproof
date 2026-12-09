# ShipProof — Architecture Overview

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## 1. High-Level System Architecture

ShipProof follows a **modular monolith API + asynchronous worker + Next.js web frontend** architecture inside a Turborepo monorepo.

```mermaid
flowchart TB
    User["User / Client Reviewer / CI"] --> Web["Next.js Web App (apps/web)"]
    Web -->|"Clerk Bearer JWT"| API["FastAPI Modular Monolith (apps/api)"]
    CI["GitHub App / CI Webhooks"] -->|"Signed Webhook"| API
    API -->|"SQLAlchemy (platform + tenant_<id>)"| PG[("PostgreSQL 16+")]
    API -->|"Enqueue Tasks"| Redis[("Redis / Valkey")]
    API -->|"Presigned URLs / Metadata"| S3[("Private S3 Storage")]
    Redis --> Worker["Celery Workers (apps/worker)"]
    Worker -->|"Tenant-Scoped Session"| PG
    Worker -->|"Artifacts / Traces"| S3
    Worker -->|"Isolated Sandboxes"| PW["Playwright & Defensive Scanners"]
    API -->|"ZDR Routing"| AI["AI Gateway (OpenRouter/OpenAI/Anthropic/Gemini/Local)"]
    Worker -->|"ZDR Routing"| AI
    API --> OTel["OpenTelemetry Collector"]
    Worker --> OTel
```

---

## 2. Core Architectural Principles

1. **Tenant Isolation Everywhere:** Every request and background job resolves an authenticated `TenantContext` and binds SQLAlchemy to the tenant's schema (`tenant_<id>`) while still enforcing resource-level RBAC.
2. **Untrusted Input Boundary:** Uploaded PRDs, repo source files, webhook payloads, and LLM responses are treated as untrusted data. No untrusted input can override system prompts, permissions, or execution paths.
3. **Defensive-Only Execution:** Workers run static checks, dependency audits, and Playwright functional tests against explicitly approved targets. No offensive exploitation.
4. **Domain-Driven Modularity:** Inside `apps/api`, each business domain separates `router.py`, `schemas.py`, `models.py`, `repository.py`, `service.py`, `policies.py` (authorization), and `tests/`.
5. **Observability by Default:** OpenTelemetry trace IDs propagate from Next.js → FastAPI → Celery → AI Gateway → PostgreSQL.
