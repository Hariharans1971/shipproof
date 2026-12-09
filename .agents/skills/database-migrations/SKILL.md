---
name: database-migrations
description: Author and verify Alembic migrations across PostgreSQL platform and tenant_<id> schemas.
---

# Database Migrations Skill

## Procedure
1. Separate `platform` schema migrations from `tenant` schema migrations.
2. Write idempotent, reversible (`upgrade` and `downgrade`) Alembic scripts.
3. Never interpolate unvalidated schema names; validate against `^tenant_[a-z0-9]{12,32}$`.
4. Test migrations against fresh and seeded multi-tenant schemas in `pytest`, verifying `platform.tenant_schemas` status tracking.
