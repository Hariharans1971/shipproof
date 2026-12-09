# Authentication Architecture (Diagram 7)

**Requirements:** `SPEC-002-AR-006` | **Related ADR:** `ADR-003` (`Proposed`)

```mermaid
sequenceDiagram
    participant U as User / Client Reviewer
    participant W as apps/web (Next.js)
    participant IdP as Clerk (via AuthProvider)
    participant A as apps/api (FastAPI)
    participant DB as PostgreSQL (platform + tenant)

    U->>W: Sign in / Accept /invite/[token]
    W->>IdP: Authenticate (MFA / Passkey / OAuth / SSO)
    IdP-->>W: Short-lived Bearer JWT
    W->>A: Request + Authorization: Bearer JWT
    A->>IdP: Fetch / Cache JWKS (key rotation)
    A->>A: Verify signature, iss, aud, exp (Fail closed 401)
    A->>DB: Resolve UserAccount, Membership & TenantContext
    A->>A: Enforce policies.py (11 roles + resource scope)
    A-->>W: Authorized Response or 401/403 + Audit Event
```

- **Lifecycle Rules:** Account deletion (`BR-002`) and SCIM deprovisioning (`BR-035`) immediately revoke active sessions and API tokens. Expired/revoked workspace or `Client Reviewer` invitations fail closed (`403`).
- **`AuthProvider` Abstraction:** Clerk handles AuthN/MFA/JWKS; ShipProof PostgreSQL owns `users`, `external_identities`, `memberships`, `invitations`, and all authorization.
