# MOD-14: AI Remediation Guidance

1. **Module ID & Name:** `MOD-14` — AI remediation guidance
2. **Business Objective:** Provide evidence-grounded, plain-English and technical explanations plus human-reviewed corrective recommendations for Unified Findings.
3. **Problems Addressed:** Nontechnical founders not understanding technical findings, and developers wasting time diagnosing complex issues.
4. **Target Personas:** Founders, developers, QA engineers, security reviewers.
5. **Scope:** Finding explanation, root-cause summary, suggested remediation steps, candidate diff preview (non-binding).
6. **Out-of-Scope:** Autonomous merging or treating AI suggestions as verified fixes (`MOD-15`, `MOD-16`).
7. **Core Features:** `MOD-14-FEAT-001` (Plain-English & technical finding explanations), `MOD-14-FEAT-002` (Suggested remediation & reviewable diff guidance).
8. **Supporting Features:** `MOD-14-FEAT-003` (User feedback rating on guidance helpfulness).
9. **Stable Feature IDs:** `MOD-14-FEAT-001`–`MOD-14-FEAT-003`.
10. **User Stories:** As a Founder, I want a plain-English explanation of why a finding matters and what my developer needs to fix.
11. **Functional Requirements:** `SPEC-001-FR-014` — System shall generate evidence-grounded remediation guidance via the AI Gateway, explicitly labeled as an AI proposal requiring human review.
12. **Non-Functional Requirements:** `SPEC-001-NFR-006` (Prompt-injection defense), `SPEC-001-NFR-015` (Cost transparency).
13. **Business Rules:** `BR-016` (AI remediation guidance is never a verified fix and cannot auto-resolve a finding).
14. **Required Inputs:** Finding details, affected code excerpt (minimal), requirement context.
15. **Expected Outputs:** Structured explanation, remediation steps, optional suggested patch.
16. **User Workflows:** Open finding → Request AI guidance → Review explanation & steps → Accept/reject proposal → Verify fix independently (`MOD-16`).
17. **Conceptual Data Entities:** `RemediationGuidance`, `GuidanceFeedback`.
18. **Roles & Permissions:** `Developer`/`QA`/`Security`/`Founder` view; `Developer`+ approves/rejects proposal.
19. **Dependencies:** `MOD-13`, `MOD-26` (AI Gateway), `SPEC-032`.
20. **Failure & Recovery States:** AI provider unavailable or ZDR policy fails → fail closed with deterministic fallback message (never leak data to non-ZDR endpoint).
21. **Security Requirements:** Isolate untrusted code/findings from system prompts; validate structured JSON output.
22. **Privacy Requirements:** Send minimal context only through verified ZDR/no-training endpoints.
23. **Accessibility Requirements:** Readable structured headings and accessible code-diff blocks.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD14-01` — Guidance renders with explicit "Requires Human Review & Independent Verification" label and fails closed if ZDR policy is unmet.
25. **Verification Methods:** `Pytest` mocked AI & fail-closed ZDR tests.
26. **Success Metrics:** Guidance acceptance rate without edits/rejections.
27. **Implementation Spec Mapping:** `SPEC-032`.
28. **Release Mapping:** `v0.3.0`.
29. **Classification:** **MVP**.
30. **Open Questions:** Token budget cap per finding explanation.
