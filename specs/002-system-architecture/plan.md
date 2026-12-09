# SPEC-002: System Architecture Plan

- **Specification:** `SPEC-002` (`docs/002-system-architecture`)
- **Status:** `In Progress (Phase B Complete — Pending Phase C Audit)`
- **Target Release:** `v0.1.0` (unreleased)

## 1. Architectural Strategy

ShipProof is architected as a **Turborepo + pnpm + uv monorepo** containing a **Next.js App Router** frontend (`apps/web`), a **FastAPI modular monolith** API (`apps/api`), and **Celery + Valkey** asynchronous workers (`apps/worker`) backed by **PostgreSQL 16+** (hybrid `platform` + `tenant_<id>` schemas with Enterprise `dedicated_db` routing) and **private S3-compatible object storage** (**SeaweedFS** local, **Cloudflare R2 / AWS S3** production).

## 2. Phase Progression

1. **Phase A / A.1 (Completed):** 15-domain technology evaluation, 30 reference repos, license review, compatibility matrix, weighted tenancy matrix, simplified AI gateway, 5 deployment profiles, and cost planning scenarios.
2. **Phase B (Current):** Complete system architecture (`28` architecture specs, `21` Mermaid diagrams), `25` `SPEC-002-AR-*` requirements, `20` `SPEC-002-AC-*` criteria, `4` API/event contracts, `4` data-model specs, `3` traceability matrices (`SPEC-001` + `SPEC-003`–`069`), `4` checklists, and `scripts/verify_spec_002.py`.
3. **Phase C (Next):** Independent architecture audit, negative-fixture tests for `verify_spec_002.py`, and consistency verification.
4. **Phase D (Future):** Explicit human review and ratification of `ADR-001`–`ADR-005` before starting `SPEC-003`.
