# SPEC-002: Logical Data Model Overview

- **Engine:** PostgreSQL `16+` (`PostgreSQL License`)
- **Tenancy Model (`ADR-002`, Proposed):** Hybrid — shared `platform` schema + isolated `tenant_<id>` schemas (`^tenant_[a-z0-9]{12,32}$`), with Enterprise `dedicated_db` routing via `platform.tenant_schemas`.
- **Binary Artifact Boundary (`ADR-005`, Proposed):** Structured business metadata and SHA-256 checksums live in PostgreSQL; binary artifacts (PRDs, traces, screenshots, PDFs, handover bundles) live in private S3-compatible object storage.

## Canonical Data Artifacts

1. [`data/entity-inventory.md`](./data/entity-inventory.md) — Complete platform-level (`14` entity groups) and tenant-scoped (`23` entity groups) conceptual inventory.
2. [`data/data-dictionary.md`](./data/data-dictionary.md) — Ownership, primary identity, tenant relationship, uniqueness, lifecycle, retention, deletion, audit, and indexing rules.
3. [`data/entity-relationships.md`](./data/entity-relationships.md) — Mermaid ER diagrams for `platform` and `tenant_<id>` schemas.
4. [`data/data-lifecycle.md`](./data/data-lifecycle.md) — Provisioning, migration, export, retention TTL, legal hold, and cascade deletion rules.
