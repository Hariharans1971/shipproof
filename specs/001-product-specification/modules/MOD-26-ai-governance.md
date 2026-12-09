# MOD-26: AI Governance

1. **Module ID & Name:** `MOD-26` — AI governance
2. **Business Objective:** Enforce provider-independent AI Gateway policies, model/provider provenance, verified ZDR/no-training endpoint rules, usage limits, and human approval accountability.
3. **Problems Addressed:** Shadow AI usage, customer code leaking to training-enabled free endpoints, and unattributed AI decisions.
4. **Target Personas:** Security reviewers, enterprise admins, AI engineers, compliance officers.
5. **Scope:** AI Gateway core (`v0.2.0`), provider/endpoint privacy verification, provenance ledger, token/cost limits, human-approval audit (`v0.7.0`).
6. **Out-of-Scope:** Training foundation models.
7. **Core Features:** `MOD-26-FEAT-001` (Provider-independent ZDR AI Gateway), `MOD-26-FEAT-002` (Model/provider provenance & ZDR policy ledger), `MOD-26-FEAT-003` (Human approval & AI cost/quota governance).
8. **Supporting Features:** `MOD-26-FEAT-004` (Endpoint privacy evidence attachment).
9. **Stable Feature IDs:** `MOD-26-FEAT-001`–`MOD-26-FEAT-004`.
10. **User Stories:** As a Security Reviewer, I want every AI call logged with provider, model, and verified ZDR policy status, failing closed if privacy rules are unmet.
11. **Functional Requirements:** `SPEC-001-FR-026` — System shall route all AI calls through `ai_gateway`, require provider-specific and endpoint-specific privacy evidence, fail closed on policy violations, and log provenance.
12. **Non-Functional Requirements:** `SPEC-001-NFR-007` (Privacy), `SPEC-001-NFR-015` (Cost transparency), `SPEC-001-NFR-016` (Auditability).
13. **Business Rules:** `BR-026` (Never assume any AI provider guarantees zero retention across all endpoints; fail closed if endpoint ZDR/no-training policy is unverified).
14. **Required Inputs:** AI request payload, tenant AI policy, approved provider/endpoint allowlist.
15. **Expected Outputs:** Provenance log (`provider`, `model`, `endpoint_tier`, `tokens`, `cost`, `zdr_verified`), gated AI response.
16. **User Workflows:** Configure tenant AI policy → Execute AI task → Verify endpoint ZDR → Log provenance & cost.
17. **Conceptual Data Entities:** `AIGatewayPolicy`, `AIProviderEndpoint`, `AIProvenanceLog`.
18. **Roles & Permissions:** `Tenant Admin`/`Security Reviewer` configure policy; `Auditor` reads provenance logs.
19. **Dependencies:** `SPEC-020` (Gateway Core), `SPEC-050` (Governance Ledger).
20. **Failure & Recovery States:** Unverified/non-ZDR endpoint → **fail closed** (`403`/policy error), never fall back silently to training-enabled endpoint.
21. **Security Requirements:** Encrypt provider API keys; isolate untrusted prompt inputs; scrub PII/prompts from telemetry.
22. **Privacy Requirements:** Zero unauthorized customer data transfers; explicit ZDR/no-training evidence per endpoint.
23. **Accessibility Requirements:** Accessible AI provenance & usage dashboard.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD26-01` — Attempting to route tenant code to a non-ZDR/unapproved endpoint fails closed and logs a policy block event.
25. **Verification Methods:** `Pytest` fail-closed AI Gateway tests with mocked providers.
26. **Success Metrics:** 100% of AI calls attributed in provenance ledger; 0 unauthorized endpoint fallbacks.
27. **Implementation Spec Mapping:** `SPEC-020` (`v0.2.0`), `SPEC-050` (`v0.7.0`).
28. **Release Mapping:** `v0.2.0` (Gateway), `v0.7.0` (Governance Ledger).
29. **Classification:** **MVP** (Gateway Core) + **Beta** (Full Governance).
30. **Open Questions:** Enterprise BYOK key-vault integration (`SPEC-050`).
