# ShipProof â€” Complete Feature Catalog (35 Modules)

**Version:** 0.0.1 (`SPEC-000` Reconciled)
**Last Updated:** 2026-12-09
**Traceability Register:** [`SPECIFICATION_REGISTER.md`](../releases/SPECIFICATION_REGISTER.md)

This catalog preserves all **35 product modules** and maps each to its delivery phase (**MVP** `v0.1.0â€“v0.3.0`, **Pilot** `v0.4.0â€“v0.5.0`, **Beta** `v0.6.0â€“v0.8.0`, **Long-Term** `v0.9.0â€“v1.0.0`) and specification IDs without silent removal or combination.

---

## 1. Complete 35-Module Matrix

| # | Product Module | Phase | Mapped Spec(s) | Core Mechanism & Evidence |
| :- | :--- | :--- | :--- | :--- |
| 1 | **Account management** | **MVP** | `SPEC-011` | User profile, signup/signin (`SPEC-008`), account onboarding, and lifecycle management. |
| 2 | **Workspaces** | **MVP** | `SPEC-007`, `SPEC-012` | Multi-tenant isolated org workspaces (`tenant_<id>` proposed) and member invitations. |
| 3 | **Project onboarding** | **MVP** | `SPEC-014` | Application registration, target ownership attestation, and environment metadata. |
| 4 | **Application discovery** | **MVP** | `SPEC-017` | Repo/manifest profiler identifying stack, routes, dependencies, and entrypoints. |
| 5 | **Application Digital Twin** | **MVP** (Map) / **Pilot** (Twin) | `SPEC-018`, `SPEC-019`, `SPEC-036` | Interactive React Flow Trust Map, Assurance Graph, and expected vs. observed state model. |
| 6 | **Defensive security** | **MVP** | `SPEC-026`, `SPEC-027`, `SPEC-067` | Static SAST/config checks, `pip-audit`/OSV, OSSF Scorecard, OWASP ASVS (no active exploitation). |
| 7 | **Code quality** | **MVP** | `SPEC-028` | Complexity, duplication, 999-line ceiling, lint, and type-check maintainability scoring. |
| 8 | **Functional QA** | **MVP** | `SPEC-029` | Sandboxed Playwright E2E and API contract tests against approved staging/preview targets. |
| 9 | **Manual QA** | **MVP** | `SPEC-030` | Guided human walkthrough checklists with screenshot and note evidence capture. |
| 10 | **Modular test packs** | **Pilot** | `SPEC-037` | Reusable parameterized domain packs (Auth, RBAC, Tenant Isolation, Billing, CRUD). |
| 11 | **Requirements intelligence** | **MVP** | `SPEC-021` | Untrusted PRD/SOW/ticket ingestion into structured, testable requirement items. |
| 12 | **Promise-to-Product verification** | **MVP** | `SPEC-022`, `SPEC-023` | Missing/incomplete feature detection and end-to-end coverage matrix against stated promises. |
| 13 | **Unified findings** | **MVP** | `SPEC-031` | Deduplicated, normalized findings inbox with severity, confidence, status, and owner. |
| 14 | **AI remediation guidance** | **MVP** | `SPEC-032` | Evidence-grounded plain-English & technical explanations (prompt-injection hardened). |
| 15 | **Controlled Safe Fix Sandbox** | **Beta** | `SPEC-047` | Isolated branch/container where candidate fixes are staged prior to human PR approval. |
| 16 | **Independent verification** | **MVP** (Basic Retest) / **Pilotâ€“Beta** (Auto Regression) | `SPEC-033`, `SPEC-039`, `SPEC-048` | Basic independent retesting in MVP; automated targeted regression verification in Pilot/Beta. |
| 17 | **Change intelligence** | **Pilot** | `SPEC-038` | Maps Git PR diffs to Assurance Graph nodes to predict blast radius and required tests. |
| 18 | **Release readiness** | **MVP** | `SPEC-033` | Policy-driven `Ready` / `Ready with approved exceptions` / `Not ready` / `Insufficient evidence` gate. |
| 19 | **Evidence Passport** | **MVP** (v1) / **Pilot** (Signed) | `SPEC-034`, `SPEC-040` | Portable, checksummed (and later signed) evidence dossier (PDF/JSON) with scope & disclaimers. |
| 20 | **Client acceptance** | **Pilot** | `SPEC-041` | Scoped `Client Reviewer` portal for milestone UAT review and formal digital sign-off. |
| 21 | **Software ownership and handover** | **Pilot** | `SPEC-042` | Handover checklist: repo access, secrets rotation, env docs, license audit, infra inventory. |
| 22 | **Experience assurance** | **Pilot** | `SPEC-043` | Automated `axe-core` WCAG 2.1/2.2 accessibility and UX verification. |
| 23 | **Performance** | **Pilot** / **GA** | `SPEC-044`, `SPEC-066` | `Lighthouse` Core Web Vitals budgets and multi-tenant scale benchmarks. |
| 24 | **Continuous monitoring** | **Beta** | `SPEC-049` | Scheduled synthetic Playwright/API health checks and post-release drift detection. |
| 25 | **Cost intelligence** | **Long-Term** | `SPEC-060` | Estimates and tracks infra, third-party API, and LLM token unit economics per feature. |
| 26 | **AI governance** | **MVP** (Gateway) / **Beta** (Ledger) | `SPEC-020`, `SPEC-050` | Provider-independent ZDR AI Gateway, provenance tracking, and human approval logs. |
| 27 | **AI evaluation** | **Beta** | `SPEC-051` | Evaluates LLM-powered features in target apps (hallucination, safety, prompt regression). |
| 28 | **Privacy readiness** | **Beta** | `SPEC-052` | PII, data-flow, retention, and consent posture verification. |
| 29 | **Compliance evidence** | **Beta** (ASVS/GDPR) / **Long-Term** (SOC2/ISO) | `SPEC-053`, `SPEC-061` | Maps Assurance Graph evidence to OWASP ASVS, GDPR, SOC 2, and ISO 27001 controls. |
| 30 | **Integrations** | **MVP** (GitHub) / **Pilotâ€“Beta** (CI/Linear/Jira/Slack) | `SPEC-016`, `SPEC-045`, `SPEC-054` | GitHub App, PR checks, CI/CD release gates, and ticket/alert connectors. |
| 31 | **Reporting** | **MVP** (Core) / **Beta** (Executive) | `SPEC-024`, `SPEC-055` | Exportable assurance summaries and cross-app executive trend reports. |
| 32 | **Notifications** | **MVP** (Base) / **v0.2.0** (Webhooks) | `SPEC-015`, `SPEC-025` | In-app, email, and webhook alerts for assessment and release-gate events. |
| 33 | **Billing** | **Beta** | `SPEC-056`, `SPEC-057` | Subscription tiers, payment adapter, metered assessment credits, and LLM token quotas. |
| 34 | **Platform administration** | **Beta** | `SPEC-058` | Operator console for tenant lifecycle, worker queue health, feature flags, and abuse prevention. |
| 35 | **Enterprise controls** | **MVP** (RBAC) / **Betaâ€“GA** (SSO/Isolation/Policy) | `SPEC-009`, `SPEC-059`, `SPEC-062`, `SPEC-063`, `SPEC-064` | Server-side RBAC, SSO/SCIM, dedicated-DB isolation, custom policy engine, and data residency. |
