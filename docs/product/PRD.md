# ShipProof — Product Requirements Document (PRD)

**Version:** 0.0.1 (Stage 01)  
**Target Milestone:** v0.1.0  
**Last Updated:** 2026-12-09

---

## 1. Purpose & Scope

This PRD summarizes the functional, non-functional, security, and operational requirements for **ShipProof**, an AI Application Trust, Assurance & Release Platform. The canonical, detailed requirements (`SPEC-001-FR-001`–`122`, `SPEC-001-NFR-001`–`016`, `BR-001`–`035`, and 145 acceptance criteria across all 35 modules) live in [`specs/001-product-specification/spec.md`](../../specs/001-product-specification/spec.md) and [`FEATURE_CATALOG.md`](./FEATURE_CATALOG.md).

---

## 2. Product Goals & Success Metrics

| Goal | Primary Metric | Target (v0.1.0–v0.3.0 MVP) |
| :--- | :--- | :--- |
| **Fast Application Onboarding** | Time from repo/URL connection to initial Trust Map | < 5 minutes for standard web/API repos |
| **Promise-to-Product Clarity** | % of extracted requirements mapped to code/test evidence | ≥ 80% automated mapping accuracy with human review |
| **Unified Triage Efficiency** | Reduction in duplicate/noisy findings across tools | ≥ 50% deduplication into Unified Findings |
| **Release Confidence** | Deterministic Release-Readiness Gate pass/fail clarity | 100% of release decisions backed by checksummed (v1) / signed (v2) evidence |
| **Tenant & Data Isolation** | Cross-tenant data leakage incidents | 0 (enforced by schema + app-layer authz + CI tests) |

---

## 3. Core Functional Requirements

### 3.1 Workspace, Multi-Tenancy & Access Control (MVP)
- **FR-01:** Organizations (tenants) must be provisioned with strict tenant isolation (proposed PostgreSQL `platform` + `tenant_<id>` schema-per-tenant per `ADR-002`, pending `SPEC-002`) and private, tenant-scoped object storage (proposed S3-compatible storage per `ADR-005`).
- **FR-02:** Authentication via verified Bearer session tokens from an external identity provider (proposed Clerk per `ADR-003`, pending `SPEC-002`), verified server-side on every API request, paired with independent server-side RBAC across all 11 conceptual roles (`Platform Administrator`, `Tenant Owner`, `Tenant Admin`, `Project Manager`, `Developer`, `QA Engineer`, `Security Reviewer`, `Release Manager`, `Client Reviewer`, `Auditor`, `Viewer`).
- **FR-03:** Every resource-level read/write must verify both tenant membership and resource-level permissions; schema separation alone is never sufficient.

### 3.2 Application Discovery & Architecture Profiling (MVP)
- **FR-04:** Users can register an application via GitHub repository connection, uploaded archive, or approved staging target metadata.
- **FR-05:** ShipProof profiles tech stack, frameworks, entrypoints, dependencies, environment variables (keys only, never values), API routes, and data models.

### 3.3 Application Trust Map, Digital Twin & Assurance Graph (MVP -> Pilot)
- **FR-06:** Generate an interactive **Application Trust Map** (proposed React Flow) with an accessible table fallback visualizing components, external integrations, trust boundaries, and verification coverage.
- **FR-07:** Construct a **Digital Twin** model representing expected vs. observed application behavior, routes, and state transitions.
- **FR-08:** Maintain an **Application Assurance Graph** linking Requirements → Architecture Nodes → Code Modules → Test Cases → Findings → Evidence Artifacts.

### 3.4 Requirement Extraction & Promise-to-Product Verification (MVP)
- **FR-09:** Ingest PRDs, SOWs, user stories, or Linear/GitHub issues as untrusted input documents.
- **FR-10:** Extract structured, testable requirements (`Draft`/`Pending Review` until human-confirmed) and map each to implementation artifacts and the 7 canonical Promise-to-Product statuses (`Implemented and verified`, `Partially implemented`, `Missing`, `Untested`, `Inconclusive`, `Not applicable with justification`, `Evidence stale`).
- **FR-11:** Detect **Missing and Incomplete Features** (e.g., stubbed handlers, dead UI buttons, unimplemented API contracts).

### 3.5 Defensive Security, Dependency & Code Quality Assessments (MVP)
- **FR-12:** Execute and/or import defensive static checks (e.g., Ruff, mypy, Semgrep-compatible rules, `pip-audit`, OSSF Scorecard, OWASP ASVS checklists) without performing autonomous exploitation.
- **FR-13:** Assess code quality, maintainability, complexity, and oversized/duplicated module risks.

### 3.6 Automated & Guided Manual QA + Modular Test Packs (MVP -> Pilot)
- **FR-14:** Run **Automated Functional QA** (Playwright-based browser & API flows) in isolated worker sandboxes against approved staging/preview environments.
- **FR-15:** Provide **Guided Manual QA** checklists for workflows requiring human judgment, capturing screenshots, notes, and pass/fail evidence.
- **FR-16:** Support **Modular Test Packs** (e.g., Auth Pack, Checkout Pack, Multi-Tenant Isolation Pack, CRUD Pack).

### 3.7 Unified Findings, AI Explanations & Safe Fix Sandbox (MVP -> Beta)
- **FR-17:** Normalize all security, QA, requirement, accessibility, and quality issues into a **Unified Findings** model with severity, confidence, affected node, and deduplication key.
- **FR-18:** Provide **AI-Assisted Explanations** and corrective recommendations grounded in evidence, with strict prompt-injection defenses.
- **FR-19 (Beta):** Stage proposed patches in a **Controlled Safe Fix Sandbox**, running **Independent Verification & Regression Testing** before presenting a diff for human approval.

### 3.8 Release Readiness, Trust Evidence Passport & Client Acceptance (MVP -> Pilot)
- **FR-20:** Compute a **Release-Readiness Assessment** against configurable quality/security/requirement gates (`Ready`, `Ready with approved exceptions`, `Not ready`, `Insufficient evidence`).
- **FR-21:** Export a tamper-evident **Evidence Passport** (checksummed JSON/PDF v1 in MVP `v0.3.0`; cryptographically signed v2 in Pilot `v0.5.0`) summarizing scope, SHA, freshness, test coverage, findings, sign-offs, and non-certification disclaimer.
- **FR-22 (Pilot):** Provide a **Client Acceptance Workspace** and **Software Ownership & Handover** checklist for agencies, freelancers, and software buyers.

### 3.9 Accessibility, Performance, Monitoring, Cost & AI Governance (Pilot -> Long-Term)
- **FR-23 (Pilot):** Integrate `axe-core` and `Lighthouse` for **Accessibility and Performance Assessment**.
- **FR-24 (Pilot):** **Change Impact Intelligence** analyzing PR diffs against the Assurance Graph to recommend targeted regression suites.
- **FR-25 (Beta):** **Continuous Application Monitoring**, **AI Application Evaluation** (prompt/eval regression tracking), and **AI Governance & Accountability** (model usage, data retention, human sign-off logs).
- **FR-26 (Beta/Long-Term):** **Application Cost Intelligence** (infra/LLM token cost projection), **Privacy & Compliance Evidence** (ASVS/SOC 2/GDPR evidence mapping), **Subscription/Billing**, and **Platform Administration**.

---

## 4. Non-Functional Requirements

- **Security & Privacy:** Private, tenant-scoped object storage (proposed `ADR-005`) with short-lived presigned/authorized URLs, encryption at rest and in transit, zero customer source code exposure to unauthorized tenants or training-enabled LLM endpoints.
- **Modularity & Maintainability:** Modular architecture with async background workers (proposed Turborepo/FastAPI/Celery per `ADR-001`, pending `SPEC-002`), max 999 lines per manual source file (target 100–400 lines).
- **Reliability & Auditability:** Idempotent background jobs, structured OpenTelemetry tracing, immutable audit logs for auth, RBAC, findings triage, and release sign-offs.
- **No Unconditional Guarantees:** All reports and passports must state scope, timestamp, methodology, and known limitations; ShipProof never issues unconditional security guarantees.
