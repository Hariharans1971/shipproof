# ShipProof — Customer Personas

**Version:** 0.0.1 (`SPEC-001` Reconciled)
**Last Updated:** 2026-12-09

> **Canonical 17-Persona Inventory:** For the full 17-persona specification (`B2C-01`–`B2C-06` and `B2B-01`–`B2B-11`) and 11 conceptual roles, see [`specs/001-product-specification/product/user-roles-and-personas.md`](../../specs/001-product-specification/product/user-roles-and-personas.md). Below are the 5 primary narrative archetypes.

---

## 1. Primary Personas

### Persona A: Nontechnical Founder ("Maya")
- **Role:** Solo founder or early-stage CEO building an MVP using AI coding tools or a contracted agency.
- **Pain Points:** Cannot read code to verify if the app is secure, complete, or production-ready; afraid of paying final agency invoices for broken or stubbed features.
- **Jobs to Be Done:** Upload the product spec/SOW, connect the repo/staging URL, get a plain-English **Promise-to-Product** report, and see a clear Go/No-Go release verdict.
- **Key ShipProof Features:** Requirement Extraction, Missing Feature Detection, Guided Manual QA, Trust Evidence Passport.

### Persona B: Freelancer / Software Agency Lead ("Marcus")
- **Role:** Technical agency owner or senior freelance full-stack contractor delivering client apps.
- **Pain Points:** Clients question whether deliverables match the SOW; manual QA and handover documentation eat into margins; post-handover regressions cause unpaid support disputes.
- **Jobs to Be Done:** Run standardized assurance checks before milestone demos, share a **Client Acceptance Workspace**, and deliver a signed **Software Ownership & Handover** package.
- **Key ShipProof Features:** Modular Test Packs, Client Acceptance Workspace, Software Ownership & Handover, Trust Evidence Passport.

### Persona C: Senior Full-Stack / AI-First Developer ("Elena")
- **Role:** Staff or senior engineer at a fast-moving startup using Cursor, Copilot, or Claude Code heavily.
- **Pain Points:** AI tools generate plausible code fast, but introduce subtle cross-file bugs, missing auth checks, or outdated dependencies; existing security scanners are noisy.
- **Jobs to Be Done:** Run fast PR checks via GitHub Actions, inspect deduplicated **Unified Findings**, and test AI-suggested fixes in a **Safe Fix Sandbox** before merging.
- **Key ShipProof Features:** GitHub & CI/CD Integration, Unified Findings, Change Impact Intelligence, Controlled Safe Fix Sandbox.

### Persona D: Software Buyer / Technical Due Diligence Lead ("David")
- **Role:** CTO, investor, or enterprise procurement lead acquiring or licensing third-party/custom software.
- **Pain Points:** Point-in-time manual audits are slow ($15k–$50k) and miss functional completeness, license risks, and operational readiness.
- **Jobs to Be Done:** Independently profile architecture, verify open-source licenses, check defensive security posture, and verify completeness against contractual promises.
- **Key ShipProof Features:** Application Discovery & Architecture Profiling, Trust Map, License & Dependency Assessment, Trust Evidence Passport.

### Persona E: Enterprise Release & AppSec Manager ("Priya")
- **Role:** Head of Engineering Quality, AppSec, or Platform Governance at an IT company or enterprise.
- **Pain Points:** Tool sprawl across SAST, QA, accessibility, and compliance; no single source of truth for release readiness or AI-generated code accountability.
- **Jobs to Be Done:** Enforce organization-wide release gates, track AI governance, map evidence to OWASP ASVS / compliance controls, and audit every release decision.
- **Key ShipProof Features:** Application Assurance Graph, Release-Readiness Assessment, AI Governance & Accountability, Privacy & Compliance Evidence, Enterprise RBAC/SSO.
