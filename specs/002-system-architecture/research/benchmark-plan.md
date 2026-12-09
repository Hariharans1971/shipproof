# SPEC-002 Phase A: Controlled Empirical Benchmark Plan

*(No benchmarks were executed during Phase A. This plan defines the empirical validation required before scaling `ADR-002`, `ADR-001`, and `MOD-05` beyond Pilot.)*

## 1. PostgreSQL Schema-Per-Tenant Benchmarks (`ADR-002`, `SPEC-007` / `SPEC-066`)

1. **Catalog & Plan Cache Overhead:** Measure PostgreSQL `pg_catalog` size, shared-buffer/memory footprint, and P50/P95 query latency across **100**, **500**, and **2,000** active `tenant_<id>` schemas in disposable PostgreSQL 16+ containers.
2. **Fleet Alembic Migration Duration:** Measure wall-clock time, lock wait duration, and failure-isolation recovery when rolling a sample DDL migration across 100 / 500 / 2,000 schemas sequentially vs. bounded worker batches (`4`–`8` workers).
3. **Connection Pool & `SET LOCAL search_path` Saturation:** Measure PgBouncer (transaction mode) + SQLAlchemy `AsyncEngine` latency and zero-leakage correctness under concurrent multi-tenant bursts.

## 2. Assurance Graph & Worker Benchmarks (`MOD-05`, `SPEC-001-NFR-001`)

1. **Relational Graph Read Latency:** Measure recursive CTE query latency for `100`-node, `1,000`-node, and `5,000`-node Assurance Graphs against the provisional `< 300ms` P95 API read target (`SPEC-001-NFR-001`).
2. **Repo Discovery & Playwright Sandbox:** Measure wall-clock time and peak memory for `≤ 50k LOC` discovery (`< 5m` provisional target) and isolated Playwright/Valkey task throughput.
