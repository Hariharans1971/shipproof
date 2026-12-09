# ShipProof — Authentication & RBAC Architecture

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09  
**Related ADR:** [ADR-003-clerk-auth-server-rbac.md](../adr/ADR-003-clerk-auth-server-rbac.md)

---

## 1. Authentication Flow

1. **Frontend (`apps/web`):** Uses Clerk (`@clerk/nextjs`) for sign-in, MFA, passkeys, and session management.
2. **API Requests (`apps/api`):** Frontend attaches `Authorization: Bearer <clerk_jwt>` and `X-Tenant-ID: <tenant_id>` (or tenant slug in route).
3. **Server-Side Verification:** FastAPI dependency `get_current_actor()` verifies the JWT signature against Clerk's JWKS, checks `exp`, `nbf`, `iss`, and `aud`, and maps `sub` (Clerk User ID) to `platform.users.id`.
4. **Independent Server-Side Authorization:** FastAPI resolves `platform.memberships` for `(user_id, tenant_id)` and checks `policies.py` for the target resource. Clerk metadata is never trusted as the sole authorization source.

---

## 2. Role-Based Access Control (RBAC) Matrix

| Role | Scope | Key Permissions |
| :--- | :--- | :--- |
| **Owner** | Tenant | Full tenant admin, billing, tenant deletion/export, manage all members & apps. |
| **Admin** | Tenant | Manage members, integrations (GitHub/AI/S3), release policies, all apps. |
| **Assurance Engineer** | Tenant / App | Run assessments, manage Assurance Graph, triage findings, approve release gates, export Passports. |
| **Developer** | App | Connect repos, view findings, run QA, propose/test fixes in Safe Fix Sandbox (cannot override release gates). |
| **Client Reviewer** | Scoped App(s) | View **Client Acceptance Workspace**, execute **Guided Manual QA**, view **Trust Evidence Passport**, sign off acceptance. |
| **Auditor** | Tenant (Read-Only) | Read-only access to findings, Assurance Graph, audit logs, and compliance evidence. |

---

## 3. Resource-Level Authorization Rules

- **Deny by Default:** Every FastAPI route requires an explicit `require_permission(Permission.X)` dependency.
- **Project/App Scoping:** `Client Reviewer` and scoped `Developer` roles are restricted via `tenant_<id>.app_memberships` so they cannot access other applications within the same tenant.
- **Audit Logging:** All login failures, role changes, token revocations, and release-gate overrides emit immutable records to `tenant_<id>.audit_logs`.
