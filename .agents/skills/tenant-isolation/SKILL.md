---
name: tenant-isolation
description: Verify and enforce PostgreSQL schema-per-tenant isolation, connection pooling safety, and cross-tenant tests.
---

# Tenant Isolation Skill

## Invariants
1. Use `SET LOCAL search_path TO <validated_schema>, platform` inside explicit transactions—never session-level `SET search_path`.
2. Schema separation alone is never sufficient authorization; always verify `tenant_id` and `policies.py` RBAC.
3. Celery workers must validate `tenant_id` is `active` before binding a session.
4. Every PR touching DB models, repos, or auth must include/pass cross-tenant isolation tests (Tenant A vs Tenant B).
