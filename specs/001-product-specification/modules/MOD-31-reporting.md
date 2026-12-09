# MOD-31: Reporting

1. **Module ID & Name:** `MOD-31` — Reporting
2. **Business Objective:** Provide accurate project-level assurance summaries (`v0.2.0`) and cross-project executive/portfolio trend reports (`v0.8.0`).
3. **Problems Addressed:** Lack of executive and stakeholder visibility into verification coverage, finding trends, and release health.
4. **Target Personas:** Release managers, founders, agencies, product managers, enterprise leaders.
5. **Scope:** Project assurance summaries (`v0.2.0`), exportable JSON/CSV/PDF reports, multi-project executive trends (`v0.8.0`).
6. **Out-of-Scope:** Tamper-evident release Passport (`MOD-19`).
7. **Core Features:** `MOD-31-FEAT-001` (Project assurance summary & export), `MOD-31-FEAT-002` (Cross-project executive trend dashboard).
8. **Supporting Features:** `MOD-31-FEAT-003` (Scheduled report digest).
9. **Stable Feature IDs:** `MOD-31-FEAT-001`–`MOD-31-FEAT-003`.
10. **User Stories:** As an Engineering Leader, I want an executive report showing requirement coverage and open Critical findings across all workspace projects.
11. **Functional Requirements:** `SPEC-001-FR-031` — System shall generate tenant-scoped reports whose metrics reconcile deterministically with underlying database records.
12. **Non-Functional Requirements:** `SPEC-001-NFR-011` (Data integrity), `SPEC-001-NFR-001` (Report latency).
13. **Business Rules:** `BR-031` (Reports must respect project-level RBAC so scoped users never see metrics for unauthorized projects).
14. **Required Inputs:** Project/workspace filters, date range.
15. **Expected Outputs:** Rendered report charts/tables, downloadable JSON/CSV/PDF.
16. **User Workflows:** Open Reports → Filter by project/date → Inspect trends → Export.
17. **Conceptual Data Entities:** `AssuranceReport`, `ReportSnapshot`.
18. **Roles & Permissions:** `Owner`/`Admin`/`PM`/`Release Manager`/`Auditor` view workspace reports; scoped roles see only permitted projects.
19. **Dependencies:** `MOD-12`, `MOD-13`, `SPEC-024`, `SPEC-055`.
20. **Failure & Recovery States:** No runs in date range → `empty` state with CTA to run assessment.
21. **Security Requirements:** Enforce `TenantContext` + project RBAC on every aggregation query.
22. **Privacy Requirements:** Redact secret/PII details in exported reports.
23. **Accessibility Requirements:** Accessible data tables paired with every chart.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD31-01` — Report totals match underlying finding/requirement counts and exclude unauthorized projects.
25. **Verification Methods:** `Pytest` aggregation accuracy & RBAC tests.
26. **Success Metrics:** Report export usage across active workspaces.
27. **Implementation Spec Mapping:** `SPEC-024` (`v0.2.0`), `SPEC-055` (`v0.8.0`).
28. **Release Mapping:** `v0.2.0` (Core), `v0.8.0` (Executive).
29. **Classification:** **MVP** (Core) + **Beta** (Executive).
30. **Open Questions:** Scheduled email digest cadence options.
