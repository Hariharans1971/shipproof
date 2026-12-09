# SPEC-002 Phase C: Residual Risk Register

All `16` risks (`ARCH-RISK-001`–`016`) are tracked in [`research/architecture-risk-register.md`](../research/architecture-risk-register.md) with owners, mitigations, validation plans, and residual ratings. **Key Residual Risks Requiring Deferred Runtime Validation:**

- **`ARCH-RISK-001` (`High`, Medium Residual):** Schema-per-tenant `pg_catalog` & fleet migration latency at scale — validated via `benchmark-plan.md` in `SPEC-007`/`066`.
- **`ARCH-RISK-006` (`Medium`, Medium Residual):** Clerk MAU cost for free `Client Reviewer` guests — validated via Pilot telemetry (`SPEC-041`).
- **`ARCH-RISK-009` (`Medium`, Medium Residual):** Provider differences on `legal_hold`/Object Lock (R2 vs. AWS S3) — validated in `SPEC-010`/`064`.
- **`ARCH-RISK-010` (`Medium`, Medium Residual):** Unverified dependency lockfile compatibility (`Next.js 16.5`, `FastAPI 0.166`, `SQLAlchemy 2.1.9`) — validated in `SPEC-003`–`005`.
- **`ARCH-RISK-014` (`High`, Medium Residual):** Backup restore RTO/RPO — validated via `SPEC-065` restore drills.
