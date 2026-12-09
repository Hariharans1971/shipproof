---
name: authentication-rbac
description: Implement Clerk JWT verification, server-side RBAC policies, and audit logging.
---

# Authentication & RBAC Skill

## Rules
1. Verify Clerk Bearer JWT signatures via JWKS, `iss`, `aud`, and `exp` in FastAPI.
2. Resolve roles and permissions from `platform.memberships` and `tenant_<id>.app_memberships`—never trust client-side claims alone.
3. Enforce deny-by-default permissions in domain `policies.py` (`Owner`, `Admin`, `Assurance Engineer`, `Developer`, `Client Reviewer`, `Auditor`).
4. Emit immutable audit logs for auth failures, role changes, and release-gate overrides.
