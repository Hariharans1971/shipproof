---
name: fastapi-development
description: Implement FastAPI domain modules in apps/api following ShipProof's modular monolith separation.
---

# FastAPI Development

## 1. Purpose
Implement domain-isolated FastAPI modules in `apps/api` with strict separation of concerns and server-side RBAC.

## 2. Inputs
- Approved `SPEC-XXX`, Pydantic/OpenAPI contracts, tenant schema models.

## 3. Prerequisites
- `SPEC-006` (Database), `SPEC-007` (Tenancy), `SPEC-008` (Auth), `SPEC-009` (RBAC).

## 4. Applicable Specifications
- `SPEC-006`–`SPEC-012`, `SPEC-014`–`SPEC-034`, `SPEC-036`–`SPEC-064`

## 5. Workflow
1. Create domain folder under `apps/api/src/domains/<domain>/` with `router.py`, `schemas.py`, `models.py`, `repository.py`, `service.py`, `policies.py`, `tests/`.
2. Require `get_current_actor()`, `TenantContext`, and `require_permission()` on protected routes.
3. Write unit, integration, and RBAC tests.

## 6. Restrictions
- Max 999 lines per file; no circular imports; never trust raw client-supplied schema names.

## 7. Expected Outputs
- Domain module code, OpenAPI schema updates, and `pytest` suites.

## 8. Verification Requirements
- `ruff check`, `ruff format --check`, `mypy`, and `pytest` pass.

## 9. Failure Handling
- Fail closed on auth/tenancy errors and report exact test/type failures.
