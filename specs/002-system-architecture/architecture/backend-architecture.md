# Backend Modular Monolith Architecture (Diagram 5)

**Requirements:** `SPEC-002-AR-001`, `SPEC-002-AR-002`, `SPEC-002-AR-011` | **Coverage:** All `35` Modules (`MOD-01`–`MOD-35`)

```mermaid
flowchart TB
    API["apps/api (FastAPI /api/v1)"] --> Core["core/ (config, db, tenancy, auth, rbac, otel, errors)"]
    API --> Domains["domains/ (35 Product Module Domains)"]
    Domains --> D1["Identity & Org: accounts, workspaces, projects, billing, admin, enterprise"]
    Domains --> D2["Discovery & Graph: discovery, assurance_graph, requirements, promise_to_product"]
    Domains --> D3["Assurance & QA: security, quality, functional_qa, manual_qa, test_packs, experience, perf"]
    Domains --> D4["Triage & Fix: findings, ai_guidance, fix_sandbox, independent_verification, change_intel"]
    Domains --> D5["Release & Ops: readiness, passports, acceptance, handover, monitoring, cost, ai_gov, ai_eval, privacy, compliance, integrations, reporting, notifications"]
    Domains --> Shared["adapters/ (ai_gateway, storage, github, billing)"]
```

- **Per-Module Structure:** `router.py`, `schemas.py`, `models.py`, `repository.py`, `service.py`, `policies.py`, `exceptions.py`, `events.py`, `tests/` (omitting files where a module has no events or routes).
- **Full 35-Module Ownership & Downstream Mapping:** See [`traceability/module-architecture-matrix.md`](../traceability/module-architecture-matrix.md) for every module's owned data, public interfaces, policies, events, jobs, audit rules, and downstream `SPEC-XXX`.
