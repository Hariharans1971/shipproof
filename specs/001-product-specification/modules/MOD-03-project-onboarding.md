# MOD-03: Project Onboarding

1. **Module ID & Name:** `MOD-03` — Project onboarding
2. **Business Objective:** Guide users to register an application, connect an authorized repository, attest target ownership, and configure staging environments.
3. **Problems Addressed:** Unauthorized target scanning, complex setup friction, and missing environment context.
4. **Target Personas:** Founders, developers, agencies, QA engineers, buyers.
5. **Scope:** Project creation, repo connection, staging URL registration, ownership attestation, project dashboard initialization.
6. **Out-of-Scope:** Deep code profiling (`MOD-04`) and requirements parsing (`MOD-11`).
7. **Core Features:** `MOD-03-FEAT-001` (Project CRUD & dashboard), `MOD-03-FEAT-002` (Authorized repo & staging environment registration).
8. **Supporting Features:** `MOD-03-FEAT-003` (Target ownership attestation), `MOD-03-FEAT-004` (Onboarding checklist).
9. **Stable Feature IDs:** `MOD-03-FEAT-001`–`MOD-03-FEAT-004`.
10. **User Stories:** As a Founder, I want a guided onboarding wizard to connect my repo and staging URL so ShipProof can start verifying my app safely.
11. **Functional Requirements:** `SPEC-001-FR-003` — System shall require explicit target ownership attestation before enabling dynamic functional QA against any environment URL.
12. **Non-Functional Requirements:** `SPEC-001-NFR-001` (Onboarding speed), `SPEC-001-NFR-006` (SSRF protection).
13. **Business Rules:** `BR-005` (Active QA is blocked until environment URL passes SSRF validation and ownership attestation).
14. **Required Inputs:** Project name, repo reference/upload, staging URL, attestation confirmation.
15. **Expected Outputs:** Active `Project` record, `Environment` record, onboarding status.
16. **User Workflows:** Create project → Connect repo → Register staging URL → Attest ownership → Launch discovery.
17. **Conceptual Data Entities:** `Project`, `RepositoryConnection`, `TargetEnvironment`, `OwnershipAttestation`.
18. **Roles & Permissions:** `Tenant Owner`, `Tenant Admin`, `Project Manager`, `Developer` (create/edit); `Viewer`/`Auditor` (read).
19. **Dependencies:** `MOD-02`, `MOD-30` (GitHub), `SPEC-014`.
20. **Failure & Recovery States:** Unreachable staging URL → static-only fallback mode; failed repo auth → re-authorize prompt.
21. **Security Requirements:** Block RFC1918/link-local/metadata IPs (`169.254.169.254`) on target URLs; encrypt repo tokens.
22. **Privacy Requirements:** Never store customer `.env` secret values—only key names if discovered.
23. **Accessibility Requirements:** Accessible multi-step wizard with clear error summaries.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD03-01` — Unattested or private-IP target URLs are rejected before any probe runs.
25. **Verification Methods:** `Pytest` SSRF & attestation unit tests + `Playwright` onboarding E2E.
26. **Success Metrics:** Time from project creation to first discovery run (< 5 minutes target).
27. **Implementation Spec Mapping:** `SPEC-014`.
28. **Release Mapping:** `v0.1.0`.
29. **Classification:** **MVP**.
30. **Open Questions:** DNS/meta-tag verification vs. GitHub-linked attestation UX for non-dev founders.
