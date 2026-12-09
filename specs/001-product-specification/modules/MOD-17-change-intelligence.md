# MOD-17: Change Intelligence

1. **Module ID & Name:** `MOD-17` — Change intelligence
2. **Business Objective:** Analyze Git PR diffs and requirement/environment changes against the Assurance Graph to determine blast radius, stale evidence, and required re-verification.
3. **Problems Addressed:** Running either full slow test suites on tiny edits or missing critical regressions on cross-cutting PRs.
4. **Target Personas:** Developers, QA engineers, release managers.
5. **Scope:** PR diff-to-Assurance-Graph mapping, blast-radius scoring, stale-evidence identification, recommended test pack selection.
6. **Out-of-Scope:** Generating code fixes (`MOD-14`/`15`).
7. **Core Features:** `MOD-17-FEAT-001` (PR diff impact analyzer), `MOD-17-FEAT-002` (Targeted test & evidence invalidation recommender).
8. **Supporting Features:** `MOD-17-FEAT-003` (PR risk summary comment).
9. **Stable Feature IDs:** `MOD-17-FEAT-001`–`MOD-17-FEAT-003`.
10. **User Stories:** As a Developer, I want ShipProof to tell me which requirements and tests are affected by my PR so I only re-verify what matters.
11. **Functional Requirements:** `SPEC-001-FR-017` — System shall map changed files/routes/configs to Assurance Graph nodes, mark impacted evidence `Stale`, and recommend impacted tests.
12. **Non-Functional Requirements:** `SPEC-001-NFR-001` (PR analysis latency), `SPEC-001-NFR-011` (Integrity).
13. **Business Rules:** `BR-007` (If change impact is unknown, affected evidence must be marked `Stale`/`Untested`, never `Fresh`).
14. **Required Inputs:** Git diff / commit range, Assurance Graph (`MOD-05`).
15. **Expected Outputs:** Impacted node list, invalidated evidence list, recommended test runs.
16. **User Workflows:** PR opened → Analyze diff → Invalidate impacted evidence → Trigger `MOD-16` verification.
17. **Conceptual Data Entities:** `ChangeSet`, `ImpactAnalysis`, `InvalidatedEvidence`.
18. **Roles & Permissions:** `Developer`/`QA`/`Release Manager` view; GitHub App posts PR summary.
19. **Dependencies:** `MOD-05`, `MOD-30`, `SPEC-038`.
20. **Failure & Recovery States:** Unmapped file/config change → conservative fallback marking project-wide evidence `Stale`.
21. **Security Requirements:** Read-only diff inspection; treat commit messages/diffs as untrusted.
22. **Privacy Requirements:** Store diff metadata without duplicating full repo history.
23. **Accessibility Requirements:** Accessible impact tree and diff summary.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD17-01` — Changing an auth file invalidates linked Auth requirements/tests and recommends the Auth test pack.
25. **Verification Methods:** `Pytest` graph impact fixture tests.
26. **Success Metrics:** Reduction in unnecessary test runs vs. missed regressions.
27. **Implementation Spec Mapping:** `SPEC-038`.
28. **Release Mapping:** `v0.4.0`.
29. **Classification:** **Pilot**.
30. **Open Questions:** AST-level vs. file-level dependency mapping granularity (`SPEC-038`).
