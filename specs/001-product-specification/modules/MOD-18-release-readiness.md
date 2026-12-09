# MOD-18: Release Readiness

1. **Module ID & Name:** `MOD-18` — Release readiness
2. **Business Objective:** Evaluate whether a specific release candidate revision and environment satisfy configured evidence, requirement coverage, finding, freshness, and approval gates.
3. **Problems Addressed:** Subjective "looks good to me" releases without verifiable readiness criteria.
4. **Target Personas:** Release managers, founders, agencies, buyers, enterprises.
5. **Scope:** Policy-driven readiness evaluation (`Ready`, `Ready with approved exceptions`, `Not ready`, `Insufficient evidence`), blocker list, exception & approval tracking.
6. **Out-of-Scope:** Production deployment execution (`SPEC-068`).
7. **Core Features:** `MOD-18-FEAT-001` (Release candidate readiness evaluator), `MOD-18-FEAT-002` (Configurable release gate policies & exception approvals).
8. **Supporting Features:** `MOD-18-FEAT-003` (Blocker drill-down & readiness history).
9. **Stable Feature IDs:** `MOD-18-FEAT-001`–`MOD-18-FEAT-003`.
10. **User Stories:** As a Release Manager, I want a deterministic `Ready` / `Not ready` verdict for commit SHA `abc123` on `staging` with every blocker listed.
11. **Functional Requirements:** `SPEC-001-FR-018` — System shall compute release readiness against candidate revision, environment, requirement coverage, open findings, evidence freshness, and required approvals.
12. **Non-Functional Requirements:** `SPEC-001-NFR-016` (Auditability), `SPEC-001-NFR-011` (Integrity).
13. **Business Rules:** `BR-018` (Stale or inconclusive evidence prevents `Ready` verdict and yields `Insufficient evidence` or `Not ready`; readiness never implies guaranteed security or compliance).
14. **Required Inputs:** Release candidate ID/SHA, environment ID, gate policy, Assurance Graph state.
15. **Expected Outputs:** Readiness verdict (1 of 4 states), blockers list, exception log.
16. **User Workflows:** Select release candidate → Evaluate gate → Resolve blockers or approve exception → Issue verdict → Generate Passport (`MOD-19`).
17. **Conceptual Data Entities:** `ReleaseCandidate`, `ReadinessPolicy`, `ReadinessEvaluation`, `ReleaseApproval`.
18. **Roles & Permissions:** `Release Manager`/`Tenant Owner` approve exceptions & gates; `Developer`/`QA`/`Client Reviewer` view.
19. **Dependencies:** `MOD-05`, `MOD-12`, `MOD-13`, `MOD-16`, `SPEC-033`.
20. **Failure & Recovery States:** Missing scan/QA data → `Insufficient evidence` (never `Ready`).
21. **Security Requirements:** Gate overrides require authorized role + written justification + immutable audit log.
22. **Privacy Requirements:** Redact sensitive finding internals from external stakeholder readiness summaries.
23. **Accessibility Requirements:** Clear verdict badges with text + icon + blocker checklist.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD18-01` — Open Critical finding produces `Not ready`; stale/missing evidence produces `Insufficient evidence`; approved exception produces `Ready with approved exceptions`.
25. **Verification Methods:** `Pytest` policy evaluation matrix + `Playwright` release gate E2E.
26. **Success Metrics:** 100% of production releases evaluated through readiness gate.
27. **Implementation Spec Mapping:** `SPEC-033`, `SPEC-045`.
28. **Release Mapping:** `v0.3.0` (MVP), `v0.5.0` (CI/CD Gates).
29. **Classification:** **MVP**.
30. **Open Questions:** Default policy thresholds for Free/Pro vs. Agency/Business tiers.
