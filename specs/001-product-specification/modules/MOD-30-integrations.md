# MOD-30: Integrations

1. **Module ID & Name:** `MOD-30` — Integrations
2. **Business Objective:** Connect ShipProof with external developer and product workflows (GitHub, CI/CD release gates, Linear, Jira, Slack, webhooks) via provider-independent adapters.
3. **Problems Addressed:** Manual copy-pasting of repos, issues, and release gate statuses across tools.
4. **Target Personas:** Developers, DevSecOps, product managers, agencies, enterprises.
5. **Scope:** Provider adapter architecture (`v0.1.0`), GitHub App & PR checks (`v0.2.0`), CI/CD blocking release gates (`v0.5.0`), Linear/Jira/Slack hub (`v0.7.0`).
6. **Out-of-Scope:** Writing unapproved code directly to protected branches.
7. **Core Features:** `MOD-30-FEAT-001` (Provider adapter framework & GitHub App), `MOD-30-FEAT-002` (CI/CD release gate webhook/action), `MOD-30-FEAT-003` (Linear/Jira/Slack two-way sync).
8. **Supporting Features:** `MOD-30-FEAT-004` (Integration health & token rotation status).
9. **Stable Feature IDs:** `MOD-30-FEAT-001`–`MOD-30-FEAT-004`.
10. **User Stories:** As a Developer, I want GitHub PR status checks and Linear/Jira requirement imports synced cleanly into ShipProof.
11. **Functional Requirements:** `SPEC-001-FR-030` — System shall verify signed webhooks, use least-privilege scoped tokens encrypted at rest, and isolate external payloads as untrusted data.
12. **Non-Functional Requirements:** `SPEC-001-NFR-006` (Security), `SPEC-001-NFR-002` (Reliability).
13. **Business Rules:** `BR-030` (Integration tokens are encrypted at rest and scoped to minimum required permissions; revoked integrations immediately halt sync).
14. **Required Inputs:** OAuth/App installation, signed webhook payloads, API credentials.
15. **Expected Outputs:** Synced repo/issue metadata, PR status checks, CI gate exit statuses.
16. **User Workflows:** Install integration → Verify signature/token → Sync repos/issues → Post PR/CI status.
17. **Conceptual Data Entities:** `IntegrationConnection`, `WebhookEvent`, `SyncMapping`.
18. **Roles & Permissions:** `Tenant Owner`/`Admin` install & revoke; `Developer`/`PM` use linked project integrations.
19. **Dependencies:** `SPEC-015` (Adapters), `SPEC-016` (GitHub), `SPEC-045` (CI Gates), `SPEC-054` (Hub).
20. **Failure & Recovery States:** Rate limit / expired token → exponential backoff + notify `Tenant Admin` (`MOD-32`).
21. **Security Requirements:** HMAC webhook signature verification, encrypted tokens, untrusted payload sanitization.
22. **Privacy Requirements:** Store only synced project metadata; purge tokens on disconnect.
23. **Accessibility Requirements:** Accessible integration setup & health status cards.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD30-01` — Invalid webhook signatures are rejected (`401`/`403`); valid GitHub PR events trigger status checks.
25. **Verification Methods:** `Pytest` webhook signature & mocked adapter tests.
26. **Success Metrics:** Webhook processing success rate ≥ 99% (provisional).
27. **Implementation Spec Mapping:** `SPEC-015`, `SPEC-016`, `SPEC-045`, `SPEC-054`.
28. **Release Mapping:** `v0.1.0` (Adapters), `v0.2.0` (GitHub), `v0.5.0` (CI Gates), `v0.7.0` (Hub).
29. **Classification:** **MVP** (GitHub/Adapters) + **Pilot/Beta** (CI Gates/Hub).
30. **Open Questions:** GitLab/Bitbucket support priority after GitHub (`SPEC-054`).
