# MOD-16: Independent Verification

1. **Module ID & Name:** `MOD-16` — Independent verification
2. **Business Objective:** Independently retest resolved findings and approved changes using deterministic test evidence—including basic independent retesting in MVP and automated regression verification in Pilot/Beta.
3. **Problems Addressed:** Developers or AI agents marking issues "fixed" without independent proof or introducing silent regressions.
4. **Target Personas:** QA engineers, security reviewers, release managers, developers, buyers.
5. **Scope:** Basic independent retesting on new commit/environment (`v0.3.0` MVP), targeted regression verification (`v0.4.0`), automated sandbox verification (`v0.6.0`).
6. **Out-of-Scope:** Accepting self-reported AI fix claims as verification proof.
7. **Core Features:** `MOD-16-FEAT-001` (MVP basic independent retest trigger & evidence), `MOD-16-FEAT-002` (Targeted regression suite execution), `MOD-16-FEAT-003` (Automated sandbox fix verification).
8. **Supporting Features:** `MOD-16-FEAT-004` (Verification history & regression diff).
9. **Stable Feature IDs:** `MOD-16-FEAT-001`–`MOD-16-FEAT-004`.
10. **User Stories:** As a Release Manager, I want every fixed finding independently retested against the new revision before it can be marked `Verified Fixed`.
11. **Functional Requirements:** `SPEC-001-FR-016` — System shall re-run the failing check/test on a newer revision/environment and record independent pass/fail evidence before resolving a finding.
12. **Non-Functional Requirements:** `SPEC-001-NFR-011` (Evidence integrity), `SPEC-001-NFR-002` (Reliability).
13. **Business Rules:** `BR-015` (Findings cannot be marked `Verified Fixed` without fresh independent verification evidence).
14. **Required Inputs:** Finding ID, target commit/environment, linked test/scanner check.
15. **Expected Outputs:** `VerificationRun` record, updated finding status, fresh Assurance Graph link.
16. **User Workflows:** Fix committed → Trigger independent retest → Pass → Mark `Verified Fixed` (or Fail → remain `Open`).
17. **Conceptual Data Entities:** `VerificationRun`, `VerificationOutcome`, `RegressionEvidence`.
18. **Roles & Permissions:** `QA`/`Developer`/`Security` trigger retest; `QA`/`Release Manager` review outcomes.
19. **Dependencies:** `MOD-06`, `MOD-08`, `MOD-13`, `SPEC-033`, `SPEC-039`, `SPEC-048`.
20. **Failure & Recovery States:** Retest fails or environment unavailable → finding remains `Open` (`Failed Verification` or `Inconclusive`).
21. **Security Requirements:** Verification runs execute in isolated sandboxes independent of the code-authoring agent.
22. **Privacy Requirements:** Store verification traces in private tenant S3.
23. **Accessibility Requirements:** Clear verification history timeline with text status indicators.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD16-01` — In MVP, re-running a failed check on a fixed fixture transitions the finding to `Verified Fixed` with linked trace/scan evidence.
25. **Verification Methods:** `Pytest` & `Playwright` retest workflow integration tests.
26. **Success Metrics:** 100% of `Verified Fixed` findings have linked post-fix verification runs.
27. **Implementation Spec Mapping:** `SPEC-033` (MVP Basic Retest), `SPEC-039` (Pilot), `SPEC-048` (Beta).
28. **Release Mapping:** `v0.3.0` (MVP), `v0.4.0` (Pilot), `v0.6.0` (Beta).
29. **Classification:** **MVP** (Basic Retest) + **Pilot/Beta** (Advanced Regression).
30. **Open Questions:** Exact regression pack selection heuristics (`SPEC-038`/`SPEC-039`).
