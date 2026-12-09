---
name: authentication-rbac
description: Implement Clerk JWT verification, server-side RBAC policies, and audit logging.
---

# Authentication & RBAC

## 1. Purpose
Enforce verified Bearer JWT authentication and independent server-side RBAC with immutable audit logging.

## 2. Inputs
- Approved `SPEC-008` / `SPEC-009`, role-permission matrix, Clerk/OIDC JWKS config.

## 3. Prerequisites
- `SPEC-006` and `SPEC-007` completed.

## 4. Applicable Specifications
- `SPEC-008`, `SPEC-009`, `SPEC-041`, `SPEC-058`, `SPEC-059`

## 5. Workflow
1. Verify Bearer JWT signature (JWKS), `iss`, `aud`, and `exp` in FastAPI.
2. Resolve user/tenant roles from `platform.memberships` and `tenant_<id>.app_memberships`.
3. Enforce deny-by-default permissions in domain `policies.py`.
4. Emit immutable audit logs for auth failures, role changes, and gate overrides.

## 6. Restrictions
- Never trust frontend claims or Clerk metadata alone for authorization.

## 7. Expected Outputs
- Auth verifier, `policies.py` RBAC matrix, audit log hooks, and security tests.

## 8. Verification Requirements
- `pytest` RBAC matrix tests + `@clerk/testing` E2E auth tests pass.

## 9. Failure Handling
- Fail closed (`401`/`403`) on missing/invalid tokens or indeterminate permissions.
