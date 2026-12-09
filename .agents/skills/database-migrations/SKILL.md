---
name: database-migrations
description: Author and verify Alembic migrations across PostgreSQL platform and tenant_<id> schemas.
---

# Database Migrations

## 1. Purpose
Author safe, reversible Alembic migrations for `platform` and `tenant_<id>` PostgreSQL schemas.

## 2. Inputs
- SQLAlchemy ORM model changes and `SPEC-XXX` database requirements.

## 3. Prerequisites
- `SPEC-006` (Database Foundation) and `SPEC-007` (Tenant Isolation) established.

## 4. Applicable Specifications
- `SPEC-006`, `SPEC-007`, and all specs modifying PostgreSQL schemas.

## 5. Workflow
1. Keep `platform` and `tenant` migration trees cleanly separated.
2. Generate reversible `upgrade()` and `downgrade()` scripts.
3. Validate schema names against `^tenant_[a-z0-9]{12,32}$` and update `platform.tenant_schemas`.
4. Test migration up/down round-trips in `pytest`.

## 6. Restrictions
- Never interpolate unvalidated schema names; never run destructive migrations without backup/approval.

## 7. Expected Outputs
- Reviewed Alembic revision files and passing migration tests.

## 8. Verification Requirements
- `pytest` migration up/down suite passes on fresh and seeded multi-tenant DBs.

## 9. Failure Handling
- Mark failed tenant schema as `failed` in `platform.tenant_schemas` (read-only fallback) and halt rollout.
