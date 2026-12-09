# MOD-20: Client Acceptance

1. **Module ID & Name:** `MOD-20` — Client acceptance
2. **Business Objective:** Provide a project-scoped workspace where authorized client reviewers can inspect deliverables, requirements, evidence, and outstanding issues, and record acceptance decisions.
3. **Problems Addressed:** Informal email/Slack milestone approvals that lead to scope disputes and unpaid invoices.
4. **Target Personas:** Agencies, freelancers, client reviewers, software buyers, project managers.
5. **Scope:** Client invitation, project-scoped portal, deliverable/evidence review, comments, change requests, acceptance verdicts (`Final Acceptance`, `Conditional Acceptance`, `Rejected`), acceptance history.
6. **Out-of-Scope:** Legally binding e-signature/notarization or automatic transfer of credentials/ownership (`MOD-21`).
7. **Core Features:** `MOD-20-FEAT-001` (Project-scoped Client Acceptance Workspace), `MOD-20-FEAT-002` (Deliverable & evidence review with comments/change requests), `MOD-20-FEAT-003` (Formal acceptance decision & history).
8. **Supporting Features:** `MOD-20-FEAT-004` (Guest access expiration & revocation).
9. **Stable Feature IDs:** `MOD-20-FEAT-001`–`MOD-20-FEAT-004`.
10. **User Stories:** As a Client Reviewer, I want to review promised deliverables, see test evidence and open issues, and record conditional or final acceptance.
11. **Functional Requirements:** `SPEC-001-FR-020` — System shall isolate `Client Reviewer` access to invited projects only, disclose outstanding issues, and record immutable acceptance decisions with history.
12. **Non-Functional Requirements:** `SPEC-001-NFR-006` (Scoped authz), `SPEC-001-NFR-016` (Auditability).
13. **Business Rules:** `BR-020` (Client acceptance records product milestone sign-off, never legal certification; `Client Reviewer` guests do not consume paid developer seats).
14. **Required Inputs:** Project invite, Evidence Passport (`MOD-19`), client verdict, comments/change requests.
15. **Expected Outputs:** Immutable `AcceptanceDecision` record, audit log, notification (`MOD-32`).
16. **User Workflows:** Agency invites client → Client reviews deliverables & Passport → Client submits decision/comments → Agency resolves or archives.
17. **Conceptual Data Entities:** `ClientAcceptanceCycle`, `AcceptanceDecision`, `ClientComment`, `ChangeRequestItem`.
18. **Roles & Permissions:** `Client Reviewer` (scoped review & verdict); `PM`/`Owner` manage invites; `Client Reviewer` cannot access other projects/workspaces.
19. **Dependencies:** `MOD-02`, `MOD-19`, `SPEC-009`, `SPEC-041`.
20. **Failure & Recovery States:** Expired guest invite → permission-denied state with request-renewal prompt.
21. **Security Requirements:** Strict project-level RBAC, revocable guest tokens, full access audit trail.
22. **Privacy Requirements:** Hide internal developer-only notes and sensitive repo secrets from client view.
23. **Accessibility Requirements:** WCAG 2.1/2.2 AA compliant client portal for nontechnical reviewers.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD20-01` — `Client Reviewer` can access only the invited project, record acceptance/rejection, and is blocked (`403`) from all other projects.
25. **Verification Methods:** `Playwright` RBAC E2E + `Pytest` permission tests.
26. **Success Metrics:** Agency pilot milestone acceptance completion rate.
27. **Implementation Spec Mapping:** `SPEC-041`.
28. **Release Mapping:** `v0.5.0`.
29. **Classification:** **Pilot**.
30. **Open Questions:** Maximum concurrent `Client Reviewer` guests per Agency/Business tier.
