# MOD-09: Manual QA

1. **Module ID & Name:** `MOD-09` — Manual QA
2. **Business Objective:** Guide humans (QA engineers, founders, client reviewers) through structured UAT checklists and capture reproducible screenshot/note evidence.
3. **Problems Addressed:** Unstructured manual testing in spreadsheets/Slack with no audit trail or link to requirements.
4. **Target Personas:** QA engineers, founders, client reviewers, agencies, product managers.
5. **Scope:** Guided manual QA checklists, step-by-step pass/fail/skip/blocked recording, screenshot/file evidence upload.
6. **Out-of-Scope:** Automated browser execution (`MOD-08`).
7. **Core Features:** `MOD-09-FEAT-001` (Guided manual QA checklist runner), `MOD-09-FEAT-002` (Manual evidence upload & annotation).
8. **Supporting Features:** `MOD-09-FEAT-003` (Requirement-linked UAT sign-off).
9. **Stable Feature IDs:** `MOD-09-FEAT-001`–`MOD-09-FEAT-003`.
10. **User Stories:** As a Nontechnical Founder, I want a plain-English checklist to test key flows and upload screenshots so I can verify my app before launch.
11. **Functional Requirements:** `SPEC-001-FR-009` — System shall provide guided manual QA checklists linked to requirements, supporting `Passed`, `Failed`, `Skipped`, and `Inconclusive` outcomes with S3 evidence uploads.
12. **Non-Functional Requirements:** `SPEC-001-NFR-005` (Accessibility), `SPEC-001-NFR-011` (Evidence integrity).
13. **Business Rules:** `BR-011` (Failed manual QA steps automatically generate or link a Unified Finding).
14. **Required Inputs:** Checklist steps, tester verdict, notes, screenshot/attachment.
15. **Expected Outputs:** Recorded manual test execution, S3 evidence object, linked finding (if failed).
16. **User Workflows:** Open checklist → Execute step in app → Record verdict & upload screenshot → Update Assurance Graph.
17. **Conceptual Data Entities:** `ManualChecklist`, `ManualStep`, `ManualExecution`, `ManualEvidence`.
18. **Roles & Permissions:** `QA Engineer`, `PM`, `Developer`, `Client Reviewer` (scoped) can execute; `Auditor` read-only.
19. **Dependencies:** `MOD-05`, `MOD-11`, `SPEC-010`, `SPEC-030`.
20. **Failure & Recovery States:** Upload failure → retry presigned upload without losing step notes.
21. **Security Requirements:** MIME/magic-byte validation on uploaded screenshots; tenant-scoped S3 keys.
22. **Privacy Requirements:** Warn testers not to upload real production PII/passwords in screenshots.
23. **Accessibility Requirements:** Full keyboard navigation and screen-reader announcements for step status changes.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD09-01` — Completing a manual checklist step with screenshot persists S3 metadata and updates linked requirement status.
25. **Verification Methods:** `Playwright` E2E + `Pytest` upload tests.
26. **Success Metrics:** Manual QA completion rate on pilot projects.
27. **Implementation Spec Mapping:** `SPEC-030`.
28. **Release Mapping:** `v0.3.0`.
29. **Classification:** **MVP**.
30. **Open Questions:** Browser extension vs. in-app upload for screenshot capture.
