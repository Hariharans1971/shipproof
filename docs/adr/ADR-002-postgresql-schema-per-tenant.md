# ADR-002: PostgreSQL Single Database with Shared Platform Schema & Schema-Per-Tenant

- **Status:** Accepted (Conditional) — `DEC-02` & `DEC-08` Accepted (Conditional) (`SPEC-002` Phase D, Product Owner Authorization `2026-12-09`)
- **Conditions:** Hybrid tenancy (`platform` + `tenant_<id>` + Enterprise `dedicated_db`) & relational Assurance Graph CTEs require server-side RBAC (`policies.py`), `SET LOCAL search_path`, `shipproof_migrator`/`app` role separation, cross-tenant isolation tests (blocking any affected release), and `SPEC-007`/`066` benchmarks. Schema-per-tenant is not a standalone security boundary.
- **Date:** 2026-12-09
- **Deciders:** PostgreSQL Database Architect, Multi-tenant SaaS Architect, Application Security Architect

## Context

ShipProof stores sensitive application architectures, requirements, findings, and evidence metadata for multiple organizations. We evaluated three PostgreSQL multi-tenancy patterns:
1. Shared tables with Row-Level Security (RLS).
2. Single database with shared `platform` schema + separate `tenant_<id>` schemas.
3. Database-per-tenant.

## Decision

Adopt a **single PostgreSQL database with a shared `platform` schema** (tenants, users, memberships, schema registry, billing, platform audit) **and isolated `tenant_<id>` schemas** for all tenant-owned business data (applications, assurance graphs, requirements, findings, QA runs, passports, object metadata).

## Consequences

- **Positive:** Strong logical isolation against accidental missing `WHERE tenant_id = ...` bugs; straightforward tenant export and hard deletion (`DROP SCHEMA ... CASCADE`); lower infrastructure overhead than DB-per-tenant at MVP/Pilot scale.
- **Negative:** Alembic migrations must iterate across all active tenant schemas; connection pools must never leak `search_path` between requests; schema-count scaling limits must be validated via formal benchmarks before production scale.
- **Security Invariant:** Schema separation alone is **never** sufficient authorization. Every API endpoint and worker task must still verify tenant membership and resource-level RBAC.
