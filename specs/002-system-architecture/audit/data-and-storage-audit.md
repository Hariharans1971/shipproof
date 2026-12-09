# Data Model, Assurance Graph, Storage & Release Audit

- **Database & Lifecycle:** `14` `platform` + `23` `tenant_<id>` conceptual entities verified across `entity-inventory.md`, `data-dictionary.md`, `entity-relationships.md`, and `data-lifecycle.md`.
- **Assurance Graph:** PostgreSQL relational nodes/edges + recursive CTEs inside `tenant_<id>` with `Stale` invalidation (`BR-007`) and no separate graph DB.
- **Object Storage (`ADR-005`, Proposed):** `SeaweedFS` (`Apache-2.0`) local, `Cloudflare R2` / `AWS S3` prod; MinIO excluded; private buckets, 2-phase SHA-256 upload, presigned URLs, and provider-specific `legal_hold` differences documented (`ARCH-RISK-009`).
- **Release, Passport & Handover:** Deterministic 4-verdict gate (never AI-only), tamper-evident Passports (`v1`/`v2`) with live validity indicators (`SPEC-001-AC-022`), retention/deletion compliance, and `Client Reviewer` acceptance (`BR-004`, `BR-020`, `BR-021`).
