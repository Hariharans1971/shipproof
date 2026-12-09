# Database Architecture (PostgreSQL 16+)

**Requirements:** `SPEC-002-AR-005`, `SPEC-002-AR-014`, `SPEC-002-AR-021` | **Related ADR:** `ADR-002` (`Proposed`)

- **Schema Split:**
  - **`platform` Schema:** Shared control-plane tables (`users`, `external_identities`, `tenants`, `workspaces`, `memberships`, `roles`, `permissions`, `invitations`, `subscriptions`, `entitlements`, `usage_records`, `tenant_schemas`, `migration_runs`, `platform_audit_events`).
  - **`tenant_<id>` Schemas:** Isolated per-tenant business tables (`projects`, `applications`, `repo_connections`, `app_versions`, `requirements`, `features`, `components`, `assurance_nodes`, `assurance_edges`, `assessments`, `test_definitions`, `test_runs`, `findings`, `remediation_proposals`, `verification_runs`, `storage_objects`, `releases`, `passports`, `approvals`, `client_acceptances`, `handover_records`, `monitoring_events`, `notifications`, `reports`).
- **Dual Alembic Migration Trees (`SPEC-006`, `SPEC-007`):** Separate `alembic/versions/platform/` and `alembic/versions/tenant/` using `version_table_schema`.
- **Canonical Data Specs:** See [`data/entity-inventory.md`](../data/entity-inventory.md), [`data/data-dictionary.md`](../data/data-dictionary.md), [`data/entity-relationships.md`](../data/entity-relationships.md), and [`data/data-lifecycle.md`](../data/data-lifecycle.md).
