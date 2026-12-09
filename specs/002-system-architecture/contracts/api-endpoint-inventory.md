# Conceptual API Endpoint Inventory (`MOD-01` – `MOD-35`)

*(Conceptual REST routes under `/api/v1`; zero runtime endpoints implemented in `SPEC-002`.)*

| Module(s) | Conceptual Endpoint Group | Primary Operations | Target Spec(s) |
| :--- | :--- | :--- | :--- |
| `MOD-01` | `/api/v1/me`, `/api/v1/me/sessions`, `/api/v1/me/export` | Profile, prefs, session revoke, export/delete | `SPEC-008`, `011` |
| `MOD-02` | `/api/v1/workspaces`, `.../members`, `.../invitations`, `.../audit-logs` | Workspace CRUD, invites, RBAC, export/delete, audit | `SPEC-007`, `009`, `012` |
| `MOD-03` | `/api/v1/workspaces/{slug}/projects`, `.../environments`, `.../attestations` | Project CRUD, SSRF-checked env, ownership attest | `SPEC-014` |
| `MOD-04`, `05` | `.../projects/{id}/discovery`, `.../graph`, `.../digital-twin` | Trigger discovery, confidence tags, Assurance Graph | `SPEC-017`–`019`, `036` |
| `MOD-06`–`10` | `.../projects/{id}/assessments`, `.../manual-qa`, `.../test-packs` | Security, quality, Playwright QA, manual QA, packs | `SPEC-026`–`030`, `037` |
| `MOD-11`, `12` | `.../projects/{id}/requirements`, `.../promise-matrix` | Untrusted PRD upload, review, revisions, 7-state matrix | `SPEC-021`–`023` |
| `MOD-13`–`17` | `.../projects/{id}/findings`, `.../sandbox-patches`, `.../verifications`, `.../impact` | Triage, AI guidance, sandbox, `MOD-16` retest, PR impact | `SPEC-031`–`033`, `038`, `039`, `047`, `048` |
| `MOD-18`, `19` | `.../projects/{id}/readiness`, `.../passports`, `.../passports/{pid}/share` | Release gate, Passport v1/v2, expiring/revoked shares | `SPEC-033`, `034`, `040` |
| `MOD-20`, `21` | `.../projects/{id}/acceptance`, `.../handover` | Client Reviewer review/sign-off, handover bundle | `SPEC-041`, `042` |
| `MOD-22`–`25` | `.../projects/{id}/accessibility`, `.../performance`, `.../monitors`, `.../costs` | `axe-core`, Lighthouse, monitors, cost estimates | `SPEC-043`, `044`, `049`, `060`, `066` |
| `MOD-26`–`29` | `.../ai-governance`, `.../ai-evals`, `.../privacy`, `.../compliance` | ZDR policy/ledger, evals, privacy, ASVS/GDPR/SOC2 | `SPEC-020`, `050`–`053`, `061` |
| `MOD-30`–`32` | `.../integrations`, `.../reports`, `.../notifications`, `/api/v1/webhooks/*` | GitHub/Linear/Jira/Slack, exports, alerts, webhooks | `SPEC-015`, `016`, `024`, `025`, `045`, `054`, `055` |
| `MOD-33`, `35` | `/api/v1/workspaces/{slug}/billing`, `.../enterprise/{sso,scim,policies}` | 5-tier plans, usage, SSO/SCIM, residency, retention | `SPEC-009`, `056`, `057`, `059`, `062`–`064` |
| `MOD-34` | `/api/v1/admin/{tenants,queues,flags,break-glass}` | Isolated Platform Admin console (`BR-034`) | `SPEC-058` |
