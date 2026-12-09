# MOD-35: Enterprise Controls

1. **Module ID & Name:** `MOD-35` — Enterprise controls
2. **Business Objective:** Deliver enterprise-grade identity (SSO/SCIM), server-side RBAC, dedicated-DB isolation, custom policy-as-code gates, and regional data residency.
3. **Problems Addressed:** Enterprise procurement blockers around SSO, physical isolation, custom release policies, and data residency.
4. **Target Personas:** Enterprise technology departments, security teams, release managers, auditors.
5. **Scope:** Server-side RBAC (`v0.1.0`), SAML/OIDC SSO & SCIM (`v0.8.0`), dedicated-DB isolation (`v0.9.0`), custom policy engine (`v0.9.0`), multi-region residency (`v0.9.0`).
6. **Out-of-Scope:** Custom on-prem hardware appliances.
7. **Core Features:** `MOD-35-FEAT-001` (Server-side RBAC & enterprise audit), `MOD-35-FEAT-002` (SAML/OIDC SSO & SCIM), `MOD-35-FEAT-003` (Dedicated-DB isolation, custom policy engine & data residency).
8. **Supporting Features:** `MOD-35-FEAT-004` (Enterprise SLA & retention policy overrides).
9. **Stable Feature IDs:** `MOD-35-FEAT-001`–`MOD-35-FEAT-004`.
10. **User Stories:** As an Enterprise Security Lead, I want SAML SSO, SCIM deprovisioning, and regional data pinning so our compliance policies are enforced.
11. **Functional Requirements:** `SPEC-001-FR-035` — System shall enforce server-side RBAC from MVP and support enterprise SSO/SCIM, dedicated isolation, custom gates, and regional pinning in Beta/Pre-GA.
12. **Non-Functional Requirements:** `SPEC-001-NFR-006` (Isolation), `SPEC-001-NFR-007` (Residency).
13. **Business Rules:** `BR-035` (SCIM deprovisioning must immediately revoke all active user sessions and API access).
14. **Required Inputs:** SAML/OIDC metadata, SCIM directory sync, custom policy rules, region selection.
15. **Expected Outputs:** Provisioned SSO org, custom gate evaluations, region-pinned storage/DB.
16. **User Workflows:** Configure SSO/SCIM → Define custom gate policy → Enforce region pinning → Audit access.
17. **Conceptual Data Entities:** `SSOConfiguration`, `SCIMDirectory`, `CustomGatePolicy`, `ResidencyPolicy`.
18. **Roles & Permissions:** `Tenant Owner`/`Tenant Admin` configure; `Auditor` reads compliance logs.
19. **Dependencies:** `MOD-02`, `SPEC-009`, `SPEC-059`, `SPEC-062`, `SPEC-063`, `SPEC-064`.
20. **Failure & Recovery States:** IdP outage → emergency break-glass owner login with MFA + audit alert.
21. **Security Requirements:** Signed SAML assertions, encrypted DSNs for dedicated DBs, zero cross-region data egress.
22. **Privacy Requirements:** Enforce regional storage and ZDR AI endpoint pinning.
23. **Accessibility Requirements:** Accessible enterprise admin settings UI.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD35-01` — SCIM user deactivation revokes active sessions immediately; dedicated-DB tenant routes zero queries to shared DB.
25. **Verification Methods:** `Pytest` SSO/SCIM & cross-DB isolation suites.
26. **Success Metrics:** Enterprise security review pass rate.
27. **Implementation Spec Mapping:** `SPEC-009` (`v0.1.0`), `SPEC-059` (`v0.8.0`), `SPEC-062`–`SPEC-064` (`v0.9.0`).
28. **Release Mapping:** `v0.1.0` (RBAC), `v0.8.0` (SSO/SCIM), `v0.9.0` (Isolation/Policy/Residency).
29. **Classification:** **MVP** (RBAC) + **Beta/Long-Term** (Enterprise Suite).
30. **Open Questions:** Initial supported IdP list (Okta, Entra ID, Google Workspace).
