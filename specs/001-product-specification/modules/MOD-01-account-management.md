# MOD-01: Account Management

1. **Module ID & Name:** `MOD-01` — Account management
2. **Business Objective:** Enable secure user signup, signin, profile management, MFA, and account lifecycle across B2C and B2B personas.
3. **Problems Addressed:** Unverified identities, shared credentials, and lack of account recovery or deletion controls.
4. **Target Personas:** All 17 personas (B2C & B2B).
5. **Scope:** Signup, signin, email verification, MFA/passkeys, profile settings, session revocation, account deletion request.
6. **Out-of-Scope:** Workspace billing (`MOD-33`) and enterprise SSO/SCIM (`MOD-35`).
7. **Core Features:** `MOD-01-FEAT-001` (User signup & signin), `MOD-01-FEAT-002` (MFA & session management).
8. **Supporting Features:** `MOD-01-FEAT-003` (Profile & notification preferences), `MOD-01-FEAT-004` (Account export & deletion).
9. **Stable Feature IDs:** `MOD-01-FEAT-001`–`MOD-01-FEAT-004`.
10. **User Stories:** As a new user, I want to sign up and verify my identity quickly so I can create or join a workspace safely.
11. **Functional Requirements:** `SPEC-001-FR-001` — System shall authenticate users via verified Bearer tokens, support MFA, and sync internal user records without relying on client-only state.
12. **Non-Functional Requirements:** `SPEC-001-NFR-006` (Security), `SPEC-001-NFR-016` (Auditability).
13. **Business Rules:** `BR-001` (Every authenticated action resolves to a verified internal user ID); `BR-002` (Deleted accounts revoke all active sessions immediately).
14. **Required Inputs:** Email/OAuth identity, MFA challenge, profile fields.
15. **Expected Outputs:** Verified session token, internal `User` record, audit event.
16. **User Workflows:** Signup → Email/OAuth verify → Onboarding (`MOD-02`) → Session active.
17. **Conceptual Data Entities:** `UserAccount`, `AuthSession`, `AccountAuditEvent`.
18. **Roles & Permissions:** Self-service for own account; `Platform Administrator` cannot access private user tokens.
19. **Dependencies:** `SPEC-008` (Auth), `SPEC-011` (Account Management).
20. **Failure & Recovery States:** Expired token → re-auth prompt; locked account → recovery flow.
21. **Security Requirements:** Verified Bearer JWT signature, `iss`/`aud`/`exp` validation, rate-limited auth endpoints.
22. **Privacy Requirements:** Minimize stored PII; support account deletion and data export.
23. **Accessibility Requirements:** WCAG 2.1/2.2 AA compliant auth forms and keyboard navigation.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD01-01` — Unauthenticated requests return `401`; expired/invalid tokens are rejected server-side.
25. **Verification Methods:** Automated auth integration tests (`Pytest` + `Playwright`).
26. **Success Metrics:** Signup-to-active-session completion rate (provisional target ≥ 85%).
27. **Implementation Spec Mapping:** `SPEC-008`, `SPEC-011`.
28. **Release Mapping:** `v0.1.0`.
29. **Classification:** **MVP**.
30. **Open Questions:** Exact OIDC/SAML fallback timing for self-hosted enterprise (`SPEC-002` / `SPEC-059`).
