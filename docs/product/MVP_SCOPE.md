# ShipProof — MVP Scope (`v0.1.0` – `v0.3.0`)

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## 1. MVP Objective

Deliver a commercial-grade, multi-tenant **Application Assurance & Release-Readiness** platform that enables founders, developers, and agencies to connect an application, verify it against stated requirements and defensive security/QA baselines, triage unified findings, and export an evidence-backed **Trust Evidence Passport**.

---

## 2. In-Scope for MVP (`v0.1.0` – `v0.3.0`)

| Domain | MVP Scope |
| :--- | :--- |
| **Multi-Tenant Foundation** | Strict multi-tenant isolation (proposed PostgreSQL `platform` + `tenant_<id>` per `ADR-002`), verified JWT auth + server-side RBAC (proposed Clerk per `ADR-003`), private object storage with expiring/revocable access (proposed S3-compatible per `ADR-005`), audit logging. |
| **Discovery & Trust Map** | GitHub repo/archive ingestion, stack & dependency profiling, route/entrypoint discovery, interactive React Flow **Application Trust Map** (v1), core **Application Assurance Graph**. |
| **Requirements & Promise-to-Product** | Upload PRD/SOW/Markdown specs (untrusted), extract structured requirements, map to code/tests, detect **Missing & Incomplete Features**. |
| **Defensive Security & Quality** | Dependency vulnerability audit (`pip-audit`/OSV), OSSF Scorecard / SARIF import, static code quality & file-size/complexity checks, OWASP ASVS baseline checklist. |
| **Functional & Manual QA** | Automated Playwright smoke/API flow execution against approved preview/staging URLs; **Guided Manual QA** checklists with screenshot uploads. |
| **Unified Findings & AI Explanations** | Deduplicated **Unified Findings** inbox, severity/status workflow, evidence-grounded **AI-assisted explanations** (prompt-injection hardened). |
| **Release & Evidence** | Configurable **Release-Readiness Assessment** (`Ready` / `Ready with approved exceptions` / `Not ready` / `Insufficient evidence`), **Basic Independent Retesting** (`SPEC-033`), **Evidence Passport** v1 export (JSON + PDF). |
| **Integrations & Ops** | GitHub App / PR status checks, OpenTelemetry tracing, structured logging, Celery async workers. |

---

## 3. Explicitly Deferred Beyond MVP

- **Pilot (`v0.4.0–v0.5.0`):** Full Digital Twin state modeling, Modular Test Packs, Change Impact Intelligence, Independent Regression Verification, Client Acceptance Workspace, Software Ownership & Handover, Accessibility (`axe-core`) & Performance (`Lighthouse`).
- **Beta (`v0.6.0–v0.8.0`):** Controlled Safe Fix Sandbox, Continuous Application Monitoring, AI Governance & Accountability, AI Application Evaluation, Privacy & Compliance Evidence (ASVS/GDPR), Enterprise SSO/SCIM, Provider-Independent Billing & Usage Metering (`SPEC-056`/`SPEC-057`), Platform Admin Console.
- **Long-Term (`v0.9.0–v1.0.0+`):** Application Cost Intelligence, Full SOC 2 / ISO 27001 control mapping, Air-gapped / BYOC Enterprise deployment.

---

## 4. Non-Negotiable MVP Guardrails

1. **No Autonomous Exploitation:** ShipProof never executes offensive payloads or unrestricted live-target attacks.
2. **No Unconditional Guarantees:** Every Trust Evidence Passport states exact scope, timestamp, methodology, and limitations.
3. **Strict Tenant Isolation:** Cross-tenant integration tests must pass in CI before any release.
