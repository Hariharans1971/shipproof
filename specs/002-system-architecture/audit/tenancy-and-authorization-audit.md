# Tenancy, Authentication & Authorization Audit (`AUD-004`)

- **Tenancy (`ADR-002`, Proposed):** Hybrid (`platform` + `tenant_<id>` + Enterprise `dedicated_db`) weighted score `4.15/5.00` vs. `3.90` (schema-only) and `3.80` (RLS-only). Explicitly distinguishes logical, DB-enforced (`SET LOCAL search_path`, `shipproof_app`), application (`policies.py`), and operational (`tenant:{id}:` Valkey, S3 prefix) isolation. Residual risk of `shipproof_app` misbinding mitigated by mandatory negative CI tests (`SPEC-006`/`007`/`009`/`010`).
- **Auth & RBAC:** Clerk behind `AuthProvider` (JWKS, `iss`, `aud`, `exp`, rotation); PostgreSQL owns all `11` roles, `Client Reviewer` (`is_billable_seat = false`), `Platform Admin` isolation (`BR-034`), and immediate revocation (`BR-002`, `BR-035`).
