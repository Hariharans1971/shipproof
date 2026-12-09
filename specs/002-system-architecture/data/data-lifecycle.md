# Data Lifecycle, Retention & Deletion Architecture

**Requirements:** `SPEC-002-AR-005`, `SPEC-002-AR-016`, `SPEC-002-AR-019`

1. **Tenant Provisioning:** Insert `platform.tenants` (`provisioning`) → generate `tenant_<uuid_hex>` → `CREATE SCHEMA` → run `alembic/versions/tenant/` to head → record `platform.tenant_schemas` (`healthy`) → `active`.
2. **Retention & Legal Hold:** `storage_objects` enforces tier TTLs via scheduled cleanup jobs; `legal_hold = true` (`MOD-35-FEAT-004`) blocks automated purge until explicitly lifted and audited.
3. **Orphan Cleanup:** Unconfirmed `pending` uploads expire after `1h` and are deleted from private object storage.
4. **Tenant Export (`MOD-02-FEAT-003`):** Async worker exports `tenant_<id>` tables (`JSON`/`CSV`) + private object manifest into a checksummed encrypted archive.
5. **Tenant Deletion:** Soft-delete grace period → revoke all sessions/tokens → purge `tenants/{tenant_id}/` object prefix → `DROP SCHEMA tenant_<id> CASCADE` → scrub `platform` PII (retaining anonymized audit hashes if required).
