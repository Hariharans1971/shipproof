# ShipProof — Version & Specification Roadmap (`v0.0.1` – `v1.0.0`)

**Version:** 0.0.1 (Stage 01)  
**Status:** **Proposed** (Reconciled for Specification-Driven Development)  
**Last Updated:** 2026-12-09

---

## 1. Immediate Specification-Driven Development (SDD) Sequence

Before any application or infrastructure code is written, ShipProof follows this mandatory specification sequence:

1. **Merge Stage 01 Research (`docs/001-product-research`):** Complete final review and merge initial research & governance.
2. **`SPEC-000`:** Project Constitution and Engineering Governance.
3. **`SPEC-001`:** Formalize existing product research and requirements.
4. **`SPEC-002`:** System Architecture (validates proposed ADRs 001–005, PostgreSQL tenancy, Valkey/Redis, S3 storage, and AI Gateway).
5. **`SPEC-003`:** Monorepo Foundation (Turborepo + pnpm + workspace layout).
6. **`SPEC-004`:** Local Docker Infrastructure (PostgreSQL, Valkey, SeaweedFS/RustFS).
7. **`SPEC-005`:** CI and Quality Gates (GitHub Actions, Ruff, mypy, Pytest, Vitest, file-size ceiling, link checks).
8. **Approved Specification Roadmap (`SPEC-006`+):** Reconciles all 69 implementation stages across `v0.1.0`–`v1.0.0` (each module governed by a spec before implementation).

---

## 2. Version Milestones (`v0.0.1` – `v1.0.0`)

| Version | Milestone Name | Key Deliverables (Preserving All 30 Capabilities) |
| :--- | :--- | :--- |
| **`v0.0.1`** | Stage 01: Research & Governance | Product docs, 50+ competitor & 20 OSS research, proposed ADRs, architecture, security/privacy, `AGENTS.md`, 14 reusable skills. |
| **`v0.1.0`** | Platform Core & Tenancy (`SPEC-000`–`SPEC-005` + Core Modules) | Constitution, System Architecture, Monorepo scaffold, Docker Compose, CI gates, PostgreSQL `platform` + `tenant_<id>` engine, Clerk auth + RBAC, private S3 storage, Application Registry. |
| **`v0.2.0`** | Discovery, Trust Map & Requirements | GitHub App/repo profiling, React Flow Application Trust Map, Assurance Graph v1, Requirement Extraction, Missing Feature Detection, Promise-to-Product v1. |
| **`v0.3.0`** | MVP Assurance & Passport Release | Defensive security (`pip-audit`/static/ASVS), Code Quality, Automated Playwright QA, Guided Manual QA, Unified Findings, AI Explanations, Release-Readiness Gate, Trust Evidence Passport v1. |
| **`v0.4.0`** | Pilot 1: Digital Twin & Impact Intel | Behavioral Digital Twin, Modular Test Packs, Change Impact Intelligence, Independent Regression Verification. |
| **`v0.5.0`** | Pilot 2: Client Acceptance & Web Quality | Client Acceptance Workspace, Software Ownership & Handover, `axe-core` Accessibility, `Lighthouse` Performance. |
| **`v0.6.0`** | Beta 1: Safe Fix Sandbox & Monitoring | Controlled Safe Fix Sandbox (human-approved PRs), Continuous Application Monitoring. |
| **`v0.7.0`** | Beta 2: AI Governance & Compliance | AI Governance & Accountability, AI Application Evaluation, Privacy & Compliance Evidence (ASVS/GDPR). |
| **`v0.8.0`** | Beta 3: Billing & Enterprise Controls | Subscription & Billing, Usage Metering, Enterprise SSO/SCIM, Platform Admin Console. |
| **`v0.9.0`** | Pre-GA: Cost Intelligence & Hardening | Application Cost Intelligence, Full SOC 2 / ISO 27001 mapping, load testing & external security review. |
| **`v1.0.0`** | General Availability (GA) | Production SLA readiness, full enterprise isolation tier, verified GA release. |
