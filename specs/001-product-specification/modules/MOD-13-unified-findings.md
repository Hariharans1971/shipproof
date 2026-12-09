# MOD-13: Unified Findings

1. **Module ID & Name:** `MOD-13` — Unified findings
2. **Business Objective:** Normalize, deduplicate, and manage all security, code quality, functional QA, manual QA, missing-feature, accessibility, and performance findings in one inbox.
3. **Problems Addressed:** Alert fatigue across disconnected scanners and duplicate issue tracking.
4. **Target Personas:** Developers, QA engineers, security reviewers, release managers, founders.
5. **Scope:** Normalized finding schema, deduplication, severity/confidence scoring, ownership assignment, lifecycle status, accepted-exception workflow.
6. **Out-of-Scope:** Generating AI explanations (`MOD-14`) or staging fixes (`MOD-15`).
7. **Core Features:** `MOD-13-FEAT-001` (Finding normalization & deduplication), `MOD-13-FEAT-002` (Triage, assignment & exception workflow).
8. **Supporting Features:** `MOD-13-FEAT-003` (Two-way issue sync via `MOD-30`).
9. **Stable Feature IDs:** `MOD-13-FEAT-001`–`MOD-13-FEAT-003`.
10. **User Stories:** As a Developer, I want one deduplicated findings inbox linking every issue to its affected component, requirement, and evidence.
11. **Functional Requirements:** `SPEC-001-FR-013` — System shall normalize findings with severity, confidence, provenance, affected component, owner, and status (`Open`, `In Review`, `Fix Proposed`, `Verified Fixed`, `Accepted Exception`, `Dismissed`).
12. **Non-Functional Requirements:** `SPEC-001-NFR-001` (Query/filter latency), `SPEC-001-NFR-016` (Auditability).
13. **Business Rules:** `BR-015` (A finding may only transition to `Verified Fixed` after independent verification evidence in `MOD-16`; `Accepted Exception` requires approver + justification + expiration).
14. **Required Inputs:** Raw findings from `MOD-06`–`09`, `12`, `22`, `23`.
15. **Expected Outputs:** Deduplicated `Finding` records, audit trail, filtered views.
16. **User Workflows:** Ingest findings → Deduplicate → Assign owner → Triage/Remediate → Verify fixed (`MOD-16`).
17. **Conceptual Data Entities:** `UnifiedFinding`, `FindingEvidence`, `ExceptionApproval`.
18. **Roles & Permissions:** `Developer`/`QA`/`Security` triage; `Release Manager`/`Owner` approve exceptions; `Client Reviewer` views disclosed findings.
19. **Dependencies:** `MOD-05`, `SPEC-031`.
20. **Failure & Recovery States:** Malformed external SARIF → reject with validation error, preserve valid findings.
21. **Security Requirements:** Enforce resource-level authz and secret redaction on all finding payloads.
22. **Privacy Requirements:** Redact PII/secrets in exported finding summaries.
23. **Accessibility Requirements:** Accessible data table, keyboard shortcuts, and filter controls.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD13-01` — Duplicate findings from multiple runs merge cleanly; `Verified Fixed` is blocked without verification evidence.
25. **Verification Methods:** `Pytest` state-machine tests + `Vitest`/`Playwright` inbox tests.
26. **Success Metrics:** Deduplication ratio and mean time to triage.
27. **Implementation Spec Mapping:** `SPEC-031`.
28. **Release Mapping:** `v0.3.0`.
29. **Classification:** **MVP**.
30. **Open Questions:** Default exception expiration duration (e.g., 30 vs. 90 days).
