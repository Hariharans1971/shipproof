# ShipProof — Core User Journeys

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## Journey 1: Nontechnical Founder Verifies an AI-Built or Agency App (MVP)

1. **Workspace & Onboarding:** Maya signs in via the identity provider (proposed `ADR-003`), creates an isolated tenant workspace, and creates a new Application (`"Acme SaaS MVP"`).
2. **Input Ingestion:** She connects the GitHub repository (read-only) and uploads the original SOW/PRD PDF (treated as untrusted input).
3. **Discovery & Profiling:** ShipProof profiles the Next.js + FastAPI stack, detects routes, auth boundaries, and dependencies, and renders the **Application Trust Map**.
4. **Requirement Extraction & Promise-to-Product Check:** ShipProof extracts 24 requirements from the SOW and maps them to code/routes, flagging 3 missing/stubbed features (e.g., `"Password reset email"` has a UI button but no backend handler).
5. **Defensive Security & Functional QA:** Automated checks run in isolated sandboxes (`pip-audit`, Ruff/Semgrep rules, Playwright smoke tests against staging).
6. **Review & Decision:** Maya views the **Unified Findings** in plain English, completes 4 **Guided Manual QA** steps, sees a `Not ready` **Release-Readiness** status, and exports the **Evidence Passport** to share with her developer/agency.

---

## Journey 2: Developer / Agency Ships a Verified Release via GitHub (MVP -> Pilot)

1. **PR Trigger:** Elena opens a PR modifying checkout and auth middleware.
2. **Change Impact Intelligence (Pilot):** ShipProof inspects the diff against the **Application Assurance Graph** and selects the Auth and Checkout **Modular Test Packs**.
3. **Verification Run:** Automated functional QA (Playwright), defensive security/dependency checks, and code quality gates execute in isolated async workers (proposed `ADR-001`).
4. **Unified Triage:** One critical authorization finding is surfaced with evidence, line references, and an AI-assisted explanation.
5. **Safe Fix & Re-Verification (Beta):** Elena reviews a candidate fix in the **Controlled Safe Fix Sandbox**, runs **Independent Regression Testing**, approves the fix, and merges.
6. **Release Gate:** Release-readiness flips to `Ready`; ShipProof generates a signed **Trust Evidence Passport** attached to the release tag.

---

## Journey 3: Agency-to-Client Acceptance & Handover (Pilot)

1. **Client Workspace Setup:** Marcus invites his client (`Client Reviewer` role, least-privilege scoped to the project) into the **Client Acceptance Workspace**.
2. **Guided UAT:** The client walks through the **Promise-to-Product** checklist and executes **Guided Manual QA** steps with screenshot capture.
3. **Handover Verification:** Marcus completes the **Software Ownership & Handover** checklist (repository transfer, secret rotation, license register, infra inventory).
4. **Sign-Off:** Client signs off digitally; ShipProof archives the immutable **Evidence Passport** in tenant-scoped private object storage (proposed `ADR-005`).
