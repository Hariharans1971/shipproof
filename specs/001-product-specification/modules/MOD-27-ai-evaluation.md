# MOD-27: AI Evaluation

1. **Module ID & Name:** `MOD-27` — AI evaluation
2. **Business Objective:** Evaluate LLM-powered features inside target applications for prompt regressions, hallucinations, safety/jailbreak resilience, and RAG accuracy.
3. **Problems Addressed:** AI-enabled apps shipping with untested prompts, silent accuracy regressions, or prompt-injection vulnerabilities.
4. **Target Personas:** AI-assisted developers, QA engineers, product managers, enterprise AI teams.
5. **Scope:** Offline/CI evaluation datasets, prompt regression suites, safety/injection fixtures, RAG/output scoring linked to Assurance Graph.
6. **Out-of-Scope:** Evaluating ShipProof's own internal models (covered by `MOD-26` + CI).
7. **Core Features:** `MOD-27-FEAT-001` (Target AI app eval dataset & runner), `MOD-27-FEAT-002` (Prompt regression & safety/injection suite).
8. **Supporting Features:** `MOD-27-FEAT-003` (Eval score trend & Assurance Graph linking).
9. **Stable Feature IDs:** `MOD-27-FEAT-001`–`MOD-27-FEAT-003`.
10. **User Stories:** As an AI Developer, I want prompt regression and safety evals run against my app's AI endpoints before release.
11. **Functional Requirements:** `SPEC-001-FR-027` — System shall execute versioned AI evaluation suites against authorized target AI endpoints using controlled synthetic datasets and record pass/fail scores.
12. **Non-Functional Requirements:** `SPEC-001-NFR-002` (Reproducibility), `SPEC-001-NFR-006` (Safety).
13. **Business Rules:** `BR-027` (AI eval judge outputs are advisory/probabilistic and must be paired with deterministic schema/assertion checks).
14. **Required Inputs:** Eval dataset, target AI endpoint/harness, grading rubric.
15. **Expected Outputs:** Eval scores, regression diff, findings for failed safety/accuracy gates.
16. **User Workflows:** Upload/define eval dataset → Run eval suite → Compare baseline → Link to Release Readiness (`MOD-18`).
17. **Conceptual Data Entities:** `AIEvalDataset`, `AIEvalRun`, `AIEvalScore`.
18. **Roles & Permissions:** `Developer`/`QA` manage & run evals; `PM`/`Auditor` view scores.
19. **Dependencies:** `MOD-26`, `MOD-08`, `SPEC-051`.
20. **Failure & Recovery States:** Target LLM rate limit → exponential backoff; timeout → `Inconclusive`.
21. **Security Requirements:** Use only synthetic/non-PII eval fixtures; treat target AI responses as untrusted.
22. **Privacy Requirements:** Store eval datasets in private tenant S3.
23. **Accessibility Requirements:** Accessible eval comparison tables.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD27-01` — Eval runner executes a synthetic prompt-regression suite and flags degraded scores.
25. **Verification Methods:** `Pytest` mocked AI eval suite tests.
26. **Success Metrics:** Prompt regressions caught pre-release.
27. **Implementation Spec Mapping:** `SPEC-051`.
28. **Release Mapping:** `v0.7.0`.
29. **Classification:** **Beta**.
30. **Open Questions:** Supported open-source eval metric adapters (e.g., DeepEval/Ragas/Promptfoo patterns).
