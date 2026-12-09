---
name: fastapi-development
description: Implement FastAPI domain modules in apps/api following ShipProof's modular monolith separation.
---

# FastAPI Development Skill

## Standards
1. Organize by business domain under `apps/api/src/domains/<domain>/`.
2. Strictly separate `router.py`, `schemas.py`, `models.py`, `repository.py`, `service.py`, `policies.py`, and `tests/`.
3. Require `get_current_actor()` and `require_permission()` on every protected route.
4. Bind tenant-scoped SQLAlchemy sessions via `TenantContext`; never trust raw client-supplied schema names.
5. Enforce `ruff`, `mypy`, and `pytest` passing on all changes.
