# Backend 35-Module Architecture Matrix (`MOD-01` – `MOD-35`)

Every module uses `apps/api/src/domains/<domain>/` (`router.py`, `schemas.py`, `models.py`, `repository.py`, `service.py`, `policies.py`, `exceptions.py`, `events.py`, `tests/`).

| Module | Domain Package & Responsibility | Owned Data | Public Interfaces & Jobs | Policies, Audit & Tests | Downstream Spec(s) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `MOD-01` | `accounts` (Signup, MFA, profile, delete) | `User`, `ExternalIdentity` | `/api/v1/me*` | Self-service + `BR-002`; `pytest` auth | `SPEC-008`, `011` |
| `MOD-02` | `workspaces` (Tenant CRUD, invites, audit) | `Tenant`, `Membership`, `Invitation` | `/api/v1/workspaces*`; export/delete job | `Owner`/`Admin` (`BR-003`); isolation tests | `SPEC-007`, `009`, `012` |
| `MOD-03` | `projects` (Project CRUD, env attest, SSRF) | `Project`, `TargetEnvironment` | `/api/v1/.../projects*` | `BR-005` SSRF + attest; `pytest` SSRF | `SPEC-014` |
| `MOD-04` | `discovery` (Stack, routes, deps, confidence) | `Application`, `Component` | `.../discovery`; `discovery_static` job | `BR-006` `Inferred` tag; fixture tests | `SPEC-017` |
| `MOD-05` | `assurance_graph` (Trust Map, Twin, stale) | `AssuranceNode`, `AssuranceEdge` | `.../graph`, `.../digital-twin`; `revision.changed` | Project RBAC; `BR-007` stale tests | `SPEC-018`, `019`, `036` |
| `MOD-06` | `security` (SAST, SCA, secrets, ASVS) | `Assessment`, `Finding` (sec) | `.../assessments`; `discovery_static` job | `BR-008` redact; SARIF/CVE fixtures | `SPEC-026`, `027`, `067` |
| `MOD-07` | `quality` (Complexity, 999-line, trends) | `Assessment` (quality) | `.../assessments`; `discovery_static` job | `BR-009` path/line citations; `pytest` | `SPEC-028` |
| `MOD-08` | `functional_qa` (Playwright E2E, API smoke) | `TestRun`, `EvidenceArtifact` | `.../assessments`; `qa_sandbox` job | `BR-010` attested + SSRF; sandbox tests | `SPEC-029` |
| `MOD-09` | `manual_qa` (Checklists, uploads, UAT) | `TestDefinition`, `TestRun` (manual) | `.../manual-qa` | `BR-011` fail→finding; upload tests | `SPEC-030` |
| `MOD-10` | `test_packs` (Reusable/custom domain packs) | `TestDefinition` (packs) | `.../test-packs`; `qa_sandbox` job | `BR-012` prerequisites; isolation tests | `SPEC-037` |
| `MOD-11` | `requirements` (Untrusted PRD ingest, revs) | `Requirement`, `EvidenceArtifact` | `.../requirements`; `ai_gateway` job | `BR-013` Draft + injection tests | `SPEC-021` |
| `MOD-12` | `promise_to_product` (7-state coverage matrix) | `Requirement` coverage links | `.../promise-matrix` | `BR-014` justification required; `pytest` | `SPEC-022`, `023` |
| `MOD-13` | `findings` (Normalize, dedup, triage, sync) | `Finding` | `.../findings*` | `BR-015` block direct fix; RBAC tests | `SPEC-031` |
| `MOD-14` | `ai_guidance` (Explanations & diff advice) | Guidance metadata | `.../findings/{id}/guidance`; `ai_gateway` | `BR-016` never auto-resolve; mock AI | `SPEC-032` |
| `MOD-15` | `fix_sandbox` (Isolated patch, approve, PR) | `RemediationProposal` | `.../sandbox-patches` | `BR-017` `MOD-16` + human gate; `pytest` | `SPEC-047` |
| `MOD-16` | `independent_verification` (Retest, regression) | `VerificationRun` | `.../verifications`; `qa_sandbox` job | `BR-015`, `BR-017`; regression tests | `SPEC-033`, `039`, `048` |
| `MOD-17` | `change_intelligence` (PR blast radius) | Impact diffs | `.../impact` | `BR-007` conservative stale; `pytest` | `SPEC-038` |
| `MOD-18` | `readiness` (4-verdict release gate) | `ReleaseCandidate`, `Approval` | `.../readiness` | `BR-018` never AI-only; gate tests | `SPEC-033`, `045` |
| `MOD-19` | `passports` (v1/v2 JSON/PDF, share, revoke) | `EvidencePassport`, `EvidenceArtifact` | `.../passports*` | `BR-019` disclaimer + checksum tests | `SPEC-034`, `040` |
| `MOD-20` | `acceptance` (Client Reviewer portal) | `ClientAcceptanceRecord` | `.../acceptance` | `BR-004`, `BR-020`; Playwright RBAC | `SPEC-041` |
| `MOD-21` | `handover` (Checklist, bundle, rotation) | `HandoverRecord` | `.../handover` | `BR-021` human attest; checksum tests | `SPEC-042` |
| `MOD-22` | `experience` (`axe-core`, viewports) | `TestRun` (a11y) | `.../accessibility`; `qa_sandbox` job | `BR-022` non-legal note; Playwright | `SPEC-043` |
| `MOD-23` | `performance` (Lighthouse, latency, budgets) | `TestRun` (perf) | `.../performance`; `qa_sandbox` job | `BR-023` env conditions; `pytest` | `SPEC-044`, `066` |
| `MOD-24` | `monitoring` (Synthetics, drift, alerts) | `MonitoringEvent` | `.../monitors`; Beat scheduler | `BR-024` tier caps + attest; `pytest` | `SPEC-049` |
| `MOD-25` | `cost_intelligence` (Infra/LLM unit cost) | Cost estimates | `.../costs` | `BR-025` assumptions; `pytest` | `SPEC-060` |
| `MOD-26` | `ai_governance` (ZDR gateway, ledger, DPA) | AI provenance ledger | `.../ai-governance` | `BR-026` fail-closed ZDR; `pytest` | `SPEC-020`, `050` |
| `MOD-27` | `ai_evaluation` (Target AI evals & safety) | Eval datasets & runs | `.../ai-evals`; `ai_gateway` job | `BR-027` deterministic pair; mock tests | `SPEC-051` |
| `MOD-28` | `privacy` (PII posture, DPDP/GDPR) | Privacy checklists | `.../privacy` | `BR-028` disclaimer + redact; `pytest` | `SPEC-052` |
| `MOD-29` | `compliance` (ASVS/GDPR/SOC2/ISO packs) | Control mappings | `.../compliance` | `BR-029` stale→reverify; `pytest` | `SPEC-053`, `061` |
| `MOD-30` | `integrations` (GitHub, CI, trackers) | `RepositoryConnection` | `.../integrations`, `/webhooks/*` | `BR-030` encrypted tokens; `pytest` | `SPEC-015`, `016`, `045`, `054` |
| `MOD-31` | `reporting` (Project & exec exports) | `Report` | `.../reports` | `BR-031` project RBAC; `pytest` | `SPEC-024`, `055` |
| `MOD-32` | `notifications` (Feed, email, webhooks) | `Notification` | `.../notifications`; `default` job | `BR-032` no secrets; mock delivery | `SPEC-015`, `025` |
| `MOD-33` | `billing` (5-tier plans, metering, quotas) | `Subscription`, `UsageRecord` | `.../billing` | `BR-004`, `BR-033`; quota tests | `SPEC-056`, `057` |
| `MOD-34` | `admin` (Platform ops, queues, break-glass) | `PlatformAuditEvent` | `/api/v1/admin/*` | `BR-034` consent + audit; authz tests | `SPEC-058` |
| `MOD-35` | `enterprise` (RBAC, SSO/SCIM, residency) | `Role`, `Permission`, policy | `.../enterprise/*` | `BR-035` SCIM revoke; RBAC/DB tests | `SPEC-009`, `059`, `062`–`064` |
