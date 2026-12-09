# ShipProof — Multi-Tenant Database Architecture

**Version:** 0.0.1 (Stage 01)  
**Status:** **Proposed Candidate** (Pending validation in `SPEC-002: System Architecture`)  
**Last Updated:** 2026-12-09  
**Related ADR:** [ADR-002-postgresql-schema-per-tenant.md](../adr/ADR-002-postgresql-schema-per-tenant.md)

---

## 1. Architecture Comparison

| Criterion | Shared Tables + RLS | Single DB: `platform` + `tenant_<id>` Schemas (Selected) | Database-per-Tenant |
| :--- | :--- | :--- | :--- |
| **Isolation Strength** | Relies on RLS policies + `SET app.tenant_id`; one `BYPASSRLS` or missing policy leaks data. | Physical namespace separation per tenant (`tenant_<id>`); queries cannot accidentally scan another tenant's table. | Strongest physical isolation (separate DBs/instances). |
| **Operational Cost & Pooling** | Lowest; single connection pool. | Low-moderate; single Postgres instance, shared pool with strict `search_path` reset. | High; separate connection pools & instances per tenant. |
| **Export & Deletion** | Requires cascading `DELETE WHERE tenant_id = ...` across all tables. | Clean `pg_dump --schema=tenant_<id>` and `DROP SCHEMA tenant_<id> CASCADE`. | Clean DB dump/drop. |
| **Migration Complexity** | Single migration run. | Must iterate Alembic across `platform` and all active `tenant_<id>` schemas. | Must iterate across all DBs. |

**Selected Strategy:** Single PostgreSQL database with a shared `platform` schema and separate `tenant_<id>` schemas, with an Enterprise escape hatch to Database-per-Tenant for regulated customers.

---

## 2. Core Multi-Tenancy Mechanisms

1. **Tenant Provisioning:**
   - Creating an organization inserts a row in `platform.tenants` (`status = 'provisioning'`), generates an immutable, URL-safe `schema_name` (`tenant_<uuid_hex_short>`), executes `CREATE SCHEMA tenant_<id>`, runs tenant Alembic migrations to head, and transitions `status = 'active'`.
2. **Tenant Schema Registry (`platform.tenant_schemas`):**
   - Tracks `tenant_id`, `schema_name`, `schema_version` (Alembic revision), `migration_status` (`healthy`, `migrating`, `failed`), `last_migrated_at`, and `isolation_tier` (`shared_schema` | `dedicated_db`).
3. **Tenant-Aware SQLAlchemy Sessions:**
   - Every authenticated request resolves `TenantContext(tenant_id, schema_name, user_id, role)`.
   - Session checkout executes `SET LOCAL search_path TO <validated_schema_name>, platform` inside an explicit transaction block, and resets `search_path` on session close/return to pool.
   - Schema names are strictly validated against `^tenant_[a-z0-9]{12,32}$`—never interpolated from raw user input.
4. **Alembic Migration Strategy:**
   - Maintain two migration trees or `version_table_schema` targets: `platform` migrations (`alembic/versions/platform/`) and `tenant` migrations (`alembic/versions/tenant/`).
   - A `MigrationRunner` locks `platform.tenant_schemas` per tenant, upgrades `tenant_<id>` sequentially or in bounded batches, and updates `schema_version`.
5. **Connection Pool Isolation:**
   - Use SQLAlchemy `AsyncEngine` with `pool_pre_ping=True` and `SET LOCAL search_path` (scoped to transaction, never session-level `SET search_path`) so pooled connections cannot carry stale tenant state across requests.
6. **Database Roles & Privileges:**
   - `shipproof_migrator`: DDL privileges (`CREATE`, `ALTER`, `DROP`) used only during migrations/provisioning.
   - `shipproof_app`: Least-privilege DML role (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) with **no** `SUPERUSER`, **no** `BYPASSRLS`, and **no** DDL rights.
7. **Tenant-Aware Background Jobs:**
   - Every Celery task payload must carry `tenant_id` and `actor_id` (or `system_job`). The worker base class validates `tenant_id` against `platform.tenants` (`status == 'active'`) and binds the tenant-scoped SQLAlchemy session before executing domain logic.
8. **Cross-Tenant Isolation Tests:**
   - Mandatory CI integration suite creating Tenant A and Tenant B, seeding records in both, and asserting that Tenant A tokens/sessions/workers receive `403`/`404` and zero rows when querying Tenant B IDs or attempting `search_path` manipulation.
9. **Backup & Recovery:**
   - Continuous WAL archiving (PITR) + daily encrypted full snapshots. Schema-level logical backups (`pg_dump -n tenant_<id>`) enable targeted tenant restoration without rolling back other tenants.
10. **Tenant Deletion & Data Export:**
    - **Export:** Async job dumps `tenant_<id>` relational records to JSON/CSV + collects S3 artifact manifest into a time-limited encrypted archive.
    - **Deletion:** Soft-delete (`status = 'pending_deletion'`) with grace period, revoke all Clerk/API sessions, enqueue S3 prefix purge, then `DROP SCHEMA tenant_<id> CASCADE` and scrub `platform` references (preserving immutable security audit hashes if legally required).
11. **Migration Failures & Recovery:**
    - Failed tenant migrations mark `migration_status = 'failed'` in `platform.tenant_schemas` without blocking healthy tenants; failed tenants are placed in read-only maintenance mode until remediated and retried.
12. **Enterprise Isolation Requirements:**
    - `isolation_tier = 'dedicated_db'` routes `TenantContext` to a tenant-specific encrypted connection string stored in a secrets manager, using the exact same SQLAlchemy/Alembic domain models.

> **Critical Invariant:** Schema separation alone is **never** sufficient authorization. Every endpoint must enforce server-side RBAC and resource ownership checks.

---

## 3. Required Future Benchmarks (Before Production Scale)

We do not invent arbitrary tenant-per-database thresholds during Stage 01. Before scaling beyond Pilot, engineering must benchmark:
1. **PostgreSQL Catalog & Plan Cache Overhead:** Query planning latency, `pg_catalog` bloat, and memory usage across 100, 500, and 2,000+ active `tenant_<id>` schemas.
2. **Alembic Fleet Migration Duration:** Wall-clock time and lock contention when rolling a schema migration across active tenant schemas.
3. **Connection Pool Saturation:** `SET LOCAL search_path` overhead and PgBouncer/SQLAlchemy pool behavior under concurrent multi-tenant bursts.
