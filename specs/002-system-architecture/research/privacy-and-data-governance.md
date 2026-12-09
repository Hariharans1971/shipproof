# SPEC-002 Phase A: Privacy, Compliance & Data Governance (Domain O)

- **Engineering Controls vs. Legal Conclusions:** This document specifies **technical engineering controls** (`MOD-28`, `29`, `34`, `35`); it does **not** constitute legal advice or claim DPDP, GDPR, or SOC 2 compliance certification (`BR-028`).
- **Core Technical Controls:**
  - **Data Minimization & Redaction:** Collect env var *keys* only (never values); redact detected secrets immediately (`BR-008`); omit raw source/secrets from notifications and external syncs (`BR-032`).
  - **Retention, Deletion & Legal Hold:** Per-tier artifact TTLs in `storage_objects`, `legal_hold` override (`MOD-35-FEAT-004`), full tenant export (`MOD-02-FEAT-003`), and cascade deletion (`DROP SCHEMA tenant_<id> CASCADE` + object-prefix purge).
  - **Data Residency (`SPEC-064`):** Regional DB/storage routing metadata on `platform.tenants` (`isolation_region`) preventing cross-region artifact replication when pinned.
  - **Vendor Processing & AI ZDR:** Endpoint-specific ZDR/no-training allowlists (`BR-026`) and vendor DPA metadata tracking (`MOD-26-FEAT-004`).
  - **Administrative Access Control (`BR-034`):** `Platform Administrator` has zero default access to customer repos, findings, or private objects; break-glass support requires explicit `Tenant Owner` consent, TTL, and immutable audit logging.
