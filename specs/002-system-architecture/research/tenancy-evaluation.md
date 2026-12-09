# SPEC-002 Phase A.1: Database Tenancy Weighted Evaluation (`ADR-002` Proposed)

**Important Security Principle:** Schema-per-tenant is **not** inherently more secure than PostgreSQL RLS. Neither mechanism replaces server-side RBAC (`policies.py`), resource-level ownership checks, or strict `TenantContext` validation. No arbitrary tenant-count limits are invented; scaling limits require empirical benchmarks in `SPEC-006`/`SPEC-007` and `SPEC-066`.

## 1. Weighted Decision Matrix (`100%` Total Weight; Scores `1`–`5`)

| Criterion (Weight) | A. Shared Tables + RLS | B. Schema-per-Tenant (`tenant_<id>`) | C. Dedicated DB per Tenant | D. Hybrid (`B` Default + `C` Enterprise) | Reasoning |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Isolation & Access-Control Reliability (15%)** | 3 | 4 | 5 | **5** | Physical DB (5) > namespace separation (4) > row-level policy (3); all require `policies.py`. |
| **Connection Pooling (10%)** | 5 | 4 | 1 | **4** | `A`/`B` share one pool (`SET LOCAL search_path`); `C` fragments pools per tenant. |
| **Migration Complexity (10%)** | 5 | 3 | 2 | **3** | `A` runs 1 migration; `B`/`D` require fleet Alembic runner with per-tenant lock/failure tracking. |
| **Operational Burden (10%)** | 5 | 4 | 1 | **3** | Single Postgres cluster for `A`/`B`; `C` multiplies instance/backup ops; `D` isolates `C` to Enterprise. |
| **Tenant Provisioning (5%)** | 5 | 4 | 2 | **4** | `B` runs `CREATE SCHEMA` + Alembic in seconds; `C` provisions full DBs. |
| **Cross-Tenant Reporting (5%)** | 5 | 3 | 1 | **3** | `Platform Admin` aggregate health (`MOD-34`) reads `platform` metadata; customer data never cross-joined. |
| **Backup & Tenant Restoration (10%)** | 2 | 4 | 5 | **4** | `pg_dump -n tenant_<id>` enables clean schema restore without rolling back other tenants. |
| **Tenant Export & Deletion (10%)** | 2 | 5 | 5 | **5** | `DROP SCHEMA tenant_<id> CASCADE` is cleaner and less error-prone than cascading `DELETE WHERE`. |
| **Performance (10%)** | 4 | 4 | 5 | **4** | Single-tenant query plans are clean in `B`; `pg_catalog` bloat at scale requires `SPEC-007`/`066` benchmarks. |
| **Cost (5%)** | 5 | 4 | 1 | **4** | `A`/`B` share infra in Free/Pro/Agency; Enterprise pays for `dedicated_db`. |
| **Enterprise Requirements (5%)** | 2 | 3 | 5 | **5** | Regulated Enterprise (`MOD-35`, `SPEC-062`) requires physical DB/residency isolation. |
| **Developer Maintainability (5%)** | 4 | 4 | 3 | **4** | Standard SQLAlchemy models (`B` uses `SET LOCAL search_path` in session checkout). |
| **Weighted Total (`100%`)** | **3.80** | **3.90** | **3.00** | **4.15** | **Hybrid (`D`)** wins by combining MVP/Pilot cost efficiency (`B`) with Enterprise isolation (`C`). |

## 2. Provisional Recommendation & Controlled Benchmarks (`SPEC-006` / `SPEC-007`)

- **Provisional Recommendation:** **Hybrid (`platform` + `tenant_<id>` schemas default, with Enterprise `dedicated_db` routing via `platform.tenant_schemas`)**. `ADR-002` remains **`Proposed`**.
- **Controlled Validation Required (`SPEC-006` / `SPEC-007`):** Benchmark `pg_catalog` memory/plan-cache overhead, fleet Alembic migration duration, and PgBouncer + `SET LOCAL search_path` saturation at 100 / 500 / 2,000 schemas before Pilot scaling.
