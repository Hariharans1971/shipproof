# Multi-Tenant Architecture (Diagram 6)

**Requirements:** `SPEC-002-AR-005` | **Related ADR:** `ADR-002` (`Proposed`)

```mermaid
flowchart TB
    Req["Authenticated Request / Worker Job"] --> Ctx["Resolve TenantContext (tenant_id, schema_name, roles)"]
    Ctx --> Val["Validate ^tenant_[a-z0-9]{12,32}$ & status == active"]
    Val --> Pool{"isolation_tier?"}
    Pool -->|"shared_schema (Default)"| TX["BEGIN TX -> SET LOCAL search_path TO tenant_<id>, platform"]
    Pool -->|"dedicated_db (Enterprise)"| EntDB["Route to Encrypted Dedicated PostgreSQL Instance"]
    TX --> DML["Execute via shipproof_app (No SUPERUSER, No BYPASSRLS, No DDL)"]
    DML --> RBAC["Enforce policies.py + resource_id ownership check"]
```

## 1. Explicit Pre-Ratification Clarifications (`DEC-02`)

1. **Shared Runtime Role (`shipproof_app`):** Holds DML (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) across `platform` and `tenant_<id>` schemas when `search_path` is bound; has **zero** `SUPERUSER`, `BYPASSRLS`, or DDL privileges. Because `shipproof_app` is shared across schemas, schema-per-tenant is **not** an independent complete security boundary.
2. **Database vs. Application Enforcement:** Enforced jointly — DB transaction-scoped `SET LOCAL search_path` + `platform.tenant_schemas` validation **and** application `policies.py` membership/resource ownership checks.
3. **Tenant-Scoped Sessions & Background Jobs:** API resolves `TenantContext` from verified JWT + `platform.memberships`; Celery workers validate `tenant_id` is `active` in `platform.tenants` before binding a session.
4. **Connection Pooling & Migration Separation:** `pool_pre_ping=True` + transaction-scoped `SET LOCAL search_path` (never session-level `SET search_path`). Migrations run under a separate `shipproof_migrator` DDL role (`SPEC-006`, `SPEC-007`).
5. **Cache & Storage Ownership:** Valkey keys use `tenant:{tenant_id}:...` prefixes; object storage uses `tenants/{tenant_id}/...` prefixes gated by `policies.py`.
6. **Mandatory Future Tests (Deferred — Not Yet Run):** `SPEC-006`/`007`/`009`/`010` cross-tenant negative tests (Tenant A vs. B API `403`/`404`, raw `search_path` override rejection, suspended-tenant worker abort, cross-tenant presigned URL denial).
7. **Conditions Requiring RLS or Dedicated DBs:** Pivot to RLS if `SPEC-007`/`066` benchmarks show `pg_catalog` or fleet Alembic latency breaches; route Enterprise compliance/residency tenants to `dedicated_db` (`SPEC-062`).
