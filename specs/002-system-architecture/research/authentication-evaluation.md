# SPEC-002 Phase A.1: Authentication & Authorization Refinement (`ADR-003` Proposed)

**Provisional Recommendation:** **Clerk** (`MIT` SDKs, proprietary cloud) behind an internal `AuthProvider` interface for MVP (`v0.1.0`), paired with **independent server-side RBAC (`policies.py`)** in PostgreSQL. `ADR-003` remains **`Proposed`**.

## 1. Identity Provider vs. ShipProof Database Responsibilities

| Responsibility | Identity Provider (Clerk / Auth0 / WorkOS / Keycloak) | ShipProof PostgreSQL (`platform` + `tenant_<id>`) |
| :--- | :--- | :--- |
| **AuthN, MFA, Passkeys, OAuth** | Primary credential & MFA lifecycle, JWKS issuance | Stores internal `UserAccount` (`external_sub`, email, profile) |
| **Token Verification** | Issues short-lived Bearer JWTs | FastAPI verifies JWT signature (JWKS), `iss`, `aud`, `exp` on every request |
| **Workspace Memberships & Invites** | Optional org UX only (never authoritative) | Authoritative `platform.memberships`, invite tokens, TTLs, revocation (`BR-003`, `BR-004`) |
| **Tenant & Project Permissions** | None | Authoritative `tenant_<id>.app_memberships` + `policies.py` (all 11 roles) |
| **Session Lifecycle & Deletion** | IdP session/refresh tokens | Immediate session/API token revocation on account delete (`BR-002`) or SCIM (`BR-035`) |
| **Client Reviewer Guest Access** | Optional external auth or signed invite flow | Project-scoped `is_billable_seat = false`, TTL, revocation, audit log (`BR-004`) |
| **Enterprise SSO & Migration** | SAML/OIDC/SCIM (Clerk/WorkOS/Keycloak) | `AuthProvider` interface decouples `external_sub` so IdP migration preserves all RBAC/data |

## 2. Pricing & Provider Comparison

- **Clerk:** Fast MVP MFA/passkeys; monitor MAU/Org pricing for free `Client Reviewer` guests (`ARCH-RISK-006`).
- **WorkOS:** Strong Enterprise SSO/SCIM (`SPEC-059`); viable fallback if Clerk guest MAU cost spikes.
- **Auth0 / Keycloak (`Apache-2.0`):** Auth0 has higher enterprise cost; Keycloak gives full self-hosted control at higher ops burden.

## 3. All 11 Conceptual Roles → Server-Side Authorization (`policies.py`)

| Role | Scope & Server-Side Authorization Responsibility |
| :--- | :--- |
| **1. `Platform Administrator`** | Isolated `/admin/*` ops (queues, flags, tenant health); **zero** default customer repo/S3 access (`BR-034`). |
| **2. `Tenant Owner`** | Full workspace lifecycle, billing mutations, workspace export/deletion (`BR-003`), break-glass consent. |
| **3. `Tenant Admin`** | Member invites/revocation, project/integration settings, billing read-only. |
| **4. `Project Manager`** | Project creation, requirements (`MOD-11`), Promise-to-Product, Passport sharing, reports. |
| **5. `Developer`** | Repo connections, discovery, findings triage, AI guidance, Safe Fix Sandbox staging/PR export. |
| **6. `QA Engineer`** | Functional QA (`MOD-08`), Manual QA (`MOD-09`), Modular Test Packs (`MOD-10`), `MOD-16` retesting. |
| **7. `Security Reviewer`** | Defensive security (`MOD-06`), AI ZDR policy (`MOD-26`), security exception & sandbox approval. |
| **8. `Release Manager`** | Release readiness gate (`MOD-18`), exception approval, Passport generation/revocation (`MOD-19`). |
| **9. `Client Reviewer`** | Project-scoped UAT, disclosed findings, Passport download, formal acceptance verdict (`BR-004`, `BR-020`). |
| **10. `Auditor`** | Read-only scoped access to audit logs, Passports, AI provenance, and compliance evidence (`MOD-29`). |
| **11. `Viewer`** | Read-only access to assigned project dashboards, Assurance Graph, and verification history. |
