# ShipProof — Complete Feature Catalog

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

This catalog preserves all **30 product capabilities** required for ShipProof and assigns each to a delivery phase: **MVP** (`v0.1.0–v0.3.0`), **Pilot** (`v0.4.0–v0.5.0`), **Beta** (`v0.6.0–v0.8.0`), or **Long-Term** (`v0.9.0–v1.0.0+`).

---

## Capability Matrix

| # | Capability | Phase | Primary Users | Core Mechanism & Evidence |
| :- | :--- | :--- | :--- | :--- |
| 1 | **Application discovery and architecture profiling** | **MVP** | Developer, Founder | Repo/manifest parser identifying stack, routes, dependencies, and entrypoints. |
| 2 | **Application Trust Map and Digital Twin** | **MVP** (Map) / **Pilot** (Twin) | Architect, Founder, Buyer | Interactive React Flow topology of components, boundaries, and expected vs. observed state. |
| 3 | **Application Assurance Graph** | **MVP** (Core) / **Pilot** (Full) | Architect, QA, Security | Graph linking Requirements ↔ Code ↔ Tests ↔ Findings ↔ Evidence artifacts. |
| 4 | **Defensive security and dependency assessments** | **MVP** | Security, Developer | Static defensive checks (`pip-audit`, OSSF Scorecard, OWASP ASVS, SAST/SCA imports). No active exploitation. |
| 5 | **Code quality and maintainability** | **MVP** | Developer, Architect | Complexity, duplication, file-size, lint, and type-check hygiene scoring. |
| 6 | **Automated functional QA** | **MVP** | QA, Developer | Sandboxed Playwright E2E and API contract tests against approved preview/staging targets. |
| 7 | **Guided manual QA** | **MVP** | QA, Founder, Client | Structured human walkthrough checklists with screenshot/note evidence capture. |
| 8 | **Modular test packs** | **Pilot** | QA, Agency | Reusable domain packs (Auth, Billing, RBAC, Tenant Isolation, CRUD). |
| 9 | **Requirement extraction and verification** | **MVP** | PM, Founder, Buyer | Untrusted doc/PRD/ticket ingestion into structured, testable requirement items. |
| 10 | **Missing and incomplete feature detection** | **MVP** | Founder, Buyer, QA | Detects stubbed endpoints, dead UI controls, and unimplemented promised flows. |
| 11 | **Promise-to-Product Verification** | **MVP** | Buyer, Founder, Agency | End-to-end coverage matrix proving promised specs match working software. |
| 12 | **Unified findings management** | **MVP** | All Technical & QA Roles | Deduplicated, normalized findings with severity, confidence, status, and owner. |
| 13 | **AI-assisted explanations and corrective recommendations** | **MVP** | Developer, Founder | Evidence-grounded plain-English & technical remediation guidance (prompt-injection hardened). |
| 14 | **Controlled Safe Fix Sandbox** | **Beta** | Developer, Security | Isolated branch/container where candidate fixes are applied and tested prior to human PR approval. |
| 15 | **Independent verification and regression testing** | **Pilot** (Regression) / **Beta** (Fix Verify) | QA, Security | Re-runs affected Assurance Graph tests independently to confirm fixes without regressions. |
| 16 | **Change impact intelligence** | **Pilot** | Developer, QA | Maps Git PR diffs to Assurance Graph nodes to predict blast radius and required tests. |
| 17 | **Release-readiness assessment** | **MVP** | Release Manager, Founder | Policy-driven Go / Conditional / No-Go gate based on findings and requirement coverage. |
| 18 | **Trust Evidence Passport** | **MVP** (v1 Export) / **Pilot** (Signed) | Buyer, Agency, Enterprise | Portable, checksummed evidence dossier (PDF/JSON) of verification scope and results. |
| 19 | **Client acceptance workspace** | **Pilot** | Agency, Freelancer, Client | Shared, RBAC-scoped portal for milestone review, guided UAT, and formal sign-off. |
| 20 | **Software ownership and handover** | **Pilot** | Buyer, Agency, Founder | Handover checklist: repo access, secrets rotation, env docs, license audit, infra inventory. |
| 21 | **Accessibility and performance assessment** | **Pilot** | Frontend, QA, Compliance | Automated `axe-core` WCAG checks and `Lighthouse` Core Web Vitals budgets. |
| 22 | **Continuous application monitoring** | **Beta** | DevOps, SRE, Founder | Scheduled synthetic Playwright/API health checks and drift detection post-release. |
| 23 | **Application cost intelligence** | **Long-Term** | Founder, FinOps, Architect | Estimates and tracks infra, third-party API, and LLM token unit economics per feature. |
| 24 | **AI governance and accountability** | **Beta** | Enterprise, Security, Legal | Tracks AI-generated code provenance, model usage policies, ZDR compliance, and human approvals. |
| 25 | **AI application evaluation** | **Beta** | AI Engineer, QA | Evaluates LLM-powered features in target apps (hallucination, safety, prompt regression). |
| 26 | **Privacy and compliance evidence** | **Beta** (ASVS/GDPR) / **Long-Term** (SOC2/ISO) | Compliance, Security | Maps Assurance Graph evidence to OWASP ASVS, GDPR, and SOC 2 control families. |
| 27 | **GitHub and CI/CD integrations** | **MVP** (GitHub PRs) / **Pilot** (CI Gates) | Developer, DevSecOps | GitHub App, PR status checks, SARIF/artifact ingestion, and pipeline release gates. |
| 28 | **Team collaboration and enterprise controls** | **MVP** (RBAC) / **Beta** (SSO/Audit) | Enterprise Admin, Team | Multi-user workspaces, comments, mentions, SSO/SCIM, and immutable audit logs. |
| 29 | **Subscription, billing and usage management** | **Beta** | Platform Admin, Org Owner | Tiered plans, metered assessment credits, LLM token quotas, and invoice management. |
| 30 | **Platform administration** | **Beta** (Core) / **Long-Term** (Full) | ShipProof Operators | Tenant lifecycle, worker queue health, feature flags, abuse prevention, and support tooling. |

---

## Phase Distribution Summary

- **MVP (13 core capabilities):** Discovery, Trust Map (core), Assurance Graph (core), Defensive Security & Dependency checks, Code Quality, Automated Functional QA, Guided Manual QA, Requirement Extraction, Missing Feature Detection, Promise-to-Product Verification, Unified Findings, AI Explanations, Release-Readiness Assessment, Trust Evidence Passport (v1), GitHub Integration (core), RBAC.
- **Pilot (8 capabilities + expansions):** Digital Twin, Full Assurance Graph, Modular Test Packs, Independent Regression Verification, Change Impact Intelligence, Client Acceptance Workspace, Software Ownership & Handover, Accessibility & Performance (`axe-core`/`Lighthouse`).
- **Beta (7 capabilities):** Controlled Safe Fix Sandbox, Continuous Application Monitoring, AI Governance & Accountability, AI Application Evaluation, Privacy & Compliance Evidence (ASVS/GDPR), Enterprise Controls (SSO/Audit), Subscription & Billing, Platform Admin (core).
- **Long-Term (2 capabilities + enterprise scale):** Application Cost Intelligence, Full SOC 2/ISO 27001 Compliance Mapping, Full Platform Administration.
