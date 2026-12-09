---
name: tenant-isolation
description: Verify and enforce PostgreSQL schema-per-tenant isolation, connection pooling safety, and cross-tenant tests.
---

# Tenant Isolation

## 1. Purpose
Guarantee strict multi-tenant data isolation across PostgreSQL sessions, connection pools, and background workers.

## 2. Inputs
- Repository queries, SQLAlchemy session factory, Celery task base classes, `policies.py`.

## 3. Prerequisites
- `SPEC-006` and `SPEC-007` implemented (or `SPEC-002` validated).

## 4. Applicable Specifications
- `SPEC-007`, `SPEC-010`, `SPEC-015`, `SPEC-062`, and all tenant-scoped specs.

## 5. Workflow
1. Bind `SET LOCAL search_path TO <validated_schema>, platform` inside explicit transactions only.
2. Enforce `tenant_id` membership and resource-level RBAC in `policies.py`.
3. Validate `tenant_id` is `active` in Celery workers before binding sessions.
4. Execute cross-tenant isolation tests (Tenant A vs Tenant B).

## 6. Restrictions
- Never treat schema separation alone as sufficient authorization; never use session-level `SET search_path`.

## 7. Expected Outputs
- Tenant-isolated repositories/workers and passing cross-tenant isolation tests.

## 8. Verification Requirements
- Automated Tenant A vs Tenant B `pytest` isolation suite returns 403/404 and 0 leaked rows.

## 9. Failure Handling
- Block merge immediately on any cross-tenant data access or pool leakage.
