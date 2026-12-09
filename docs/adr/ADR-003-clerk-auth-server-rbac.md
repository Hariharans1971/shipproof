# ADR-003: Clerk Authentication with Independent Server-Side RBAC

- **Status:** Accepted — `DEC-03` Accepted (`SPEC-002` Phase D, Product Owner Authorization `2026-12-09`)
- **Conditions:** Clerk sits behind internal `AuthProvider` with independent PostgreSQL-backed authorization (`policies.py`, 11 roles); JWKS/RBAC verified in `SPEC-008`/`009`; pricing & enterprise parity remain subject to future validation.
- **Date:** 2026-12-09
- **Deciders:** Application Security Architect, Multi-tenant SaaS Architect

## Context

ShipProof needs secure user authentication (MFA, passkeys, OAuth, session management) without building custom password/token cryptography, while avoiding vendor lock-in for authorization and tenant permissions.

## Decision

1. Use **Clerk** for identity and authentication. The frontend obtains short-lived Clerk Bearer session tokens.
2. **Backend Verification:** FastAPI verifies every Bearer JWT signature (via Clerk JWKS), issuer, audience, and expiration on every request.
3. **Independent Server-Side Authorization:** ShipProof maintains its own `platform.users`, `platform.tenants`, and `platform.memberships` tables, plus tenant-level resource ACLs. Authorization decisions are never delegated solely to Clerk claims.

## Consequences

- **Positive:** Rapid, secure auth UX; clean decoupling so Clerk can be swapped for OIDC/Keycloak in Enterprise self-hosted deployments.
- **Negative:** Requires webhook/sync handling for user lifecycle events (email updates, account deletion).
