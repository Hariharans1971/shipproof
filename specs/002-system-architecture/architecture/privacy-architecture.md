# Privacy & Data Governance Architecture

**Requirements:** `SPEC-002-AR-008`, `SPEC-002-AR-019` | **Modules:** `MOD-26`, `MOD-28`, `MOD-29`, `MOD-34`, `MOD-35`

- **Data Classification:** `Public` (marketing/docs), `Tenant Internal` (requirements, findings, graphs), `Confidential Customer Artifact` (repos, PRDs, traces, Passports), `Restricted Secret` (tokens, detected secrets — encrypted at rest or immediately redacted, `BR-008`, `BR-030`).
- **Minimization, Retention & Legal Hold:**
  - Collect env var *keys* only; omit raw code/secrets from external notifications and syncs (`BR-032`).
  - Per-tier retention TTLs in `storage_objects` overridden by `legal_hold = true` (`MOD-35-FEAT-004`).
  - Tenant export packages relational JSON + private object manifest; confirmed deletion revokes all sessions, purges object prefixes, and runs `DROP SCHEMA tenant_<id> CASCADE`.
- **Residency & Admin Isolation:** `platform.tenants.isolation_region` pins storage/DB region (`SPEC-064`). `Platform Administrator` has zero default access to customer code/artifacts (`BR-034`).
- **Disclaimer:** Technical controls support privacy readiness only and do **not** establish GDPR, DPDP, or SOC 2 legal compliance (`BR-028`).
