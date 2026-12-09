# SPEC-002 Phase C: Expanded Architecture Risk Register (`ARCH-RISK-001` – `016`)

| Risk ID | Severity | Domain | Risk Description | Owner / Spec | Mitigation & Validation | Residual Risk |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `ARCH-RISK-001` | **High** | Tenancy | `pg_catalog` bloat or slow fleet Alembic migrations at scale. | `SPEC-007`/`066` | Batched migrations + `benchmark-plan.md` + `dedicated_db` / RLS fallback. | Medium until benchmarked |
| `ARCH-RISK-002` | **High** | Isolation | `search_path` pool leakage or `shipproof_app` misbinding across tenants. | `SPEC-007` | `SET LOCAL search_path`, `pool_pre_ping`, `policies.py` + Tenant A vs B CI tests. | Low with CI enforcement |
| `ARCH-RISK-003` | **High** | AI Privacy | Routing customer code/PRDs to non-ZDR or training-enabled LLM tier. | `SPEC-020` | Fail-closed ZDR allowlist, secret redaction (`BR-008`), deterministic CI mocks. | Low if allowlist maintained |
| `ARCH-RISK-004` | **High** | Storage | Adopting archived `minio/minio` (`AGPLv3`) or public bucket misconfig. | `SPEC-004`/`010` | Exclude MinIO; use SeaweedFS/R2/S3 private buckets + 2-phase SHA-256 check. | Low |
| `ARCH-RISK-005` | **Medium** | Workers | Celery `prefork` fails natively on Windows developer machines. | `SPEC-004` | Run Celery + Valkey in Linux Docker Compose (`SPEC-004`). | Low |
| `ARCH-RISK-006` | **Medium** | Cost / Auth | Free `Client Reviewer` guests (`BR-004`) inflating Clerk MAU billing. | `SPEC-008`/`041` | Isolate behind `AuthProvider`; monitor Pilot guest MAU telemetry. | Medium until Pilot |
| `ARCH-RISK-007` | **Medium** | Security / QA | QA sandbox SSRF probing internal metadata (`169.254.169.254`) or RFC1918. | `SPEC-014`/`029` | DNS/IP SSRF block + isolated egress firewall + target attestation (`BR-005`). | Low |
| `ARCH-RISK-008` | **High** | Worker Authz | Worker task executing with stale/revoked membership or spoofed `tenant_id`. | `SPEC-015` | Re-validate `tenant_id` active status & actor permissions in worker base class. | Low |
| `ARCH-RISK-009` | **Medium** | Storage Ops | Provider feature differences (R2 vs S3/SeaweedFS) on `legal_hold`/Object Lock. | `SPEC-010`/`064` | Enforce `legal_hold` in PG purge gate first; document provider capability gaps. | Medium on R2 Object Lock |
| `ARCH-RISK-010` | **Medium** | Dependencies | `Next.js 16.5` / `FastAPI 0.166` / `SQLAlchemy 2.1.9` lockfile friction. | `SPEC-003` | Experimental lockfile & CI verification in `SPEC-003`–`005`; no unverified pinning. | Medium until `SPEC-003` |
| `ARCH-RISK-011` | **Medium** | Availability | Third-party IdP (Clerk) or LLM provider outage halting core workflows. | `SPEC-008`/`020` | JWKS caching for short outages; `ai_gateway` ZDR-verified fallback + non-AI static checks. | Medium (external dependency) |
| `ARCH-RISK-012` | **Medium** | Cost Overrun | Unbounded LLM token or Playwright compute burn on large repos. | `SPEC-020`/`057` | Tiered routing, per-tenant token/run quotas (`BR-033`), job timeouts. | Medium until telemetry |
| `ARCH-RISK-013` | **High** | Evidence | Stale/conflicting evidence left `Fresh` after code/req/env changes. | `SPEC-019`/`038` | `assurance_edges` CTE invalidation (`BR-007`), conservative unknown-impact fallback. | Low with CTE tests |
| `ARCH-RISK-014` | **High** | DR / Backups | Unverified backup restoration or failed tenant migration rollback. | `SPEC-006`/`065` | `failed` read-only tenant isolation + mandatory `SPEC-065` restore drills. | Medium until `SPEC-065` |
| `ARCH-RISK-015` | **Medium** | Contracts | OpenAPI backend-to-frontend schema drift or queue overload. | `SPEC-005`/`015` | CI OpenAPI/TS client diff gate + Valkey rate limits & per-tenant concurrency caps. | Low |
| `ARCH-RISK-016` | **High** | Governance | `INC-001` history (`2348be8`/`889fdbd`) causing unintended file omission on `main` release. | `SPEC-005`/`069` | Mandatory pre-`main` release-tree diff, ancestry check, and human approval. | Low with CI gate |
