# SPEC-001: MVP & Pilot Scope Definition

## 1. Earliest Usable Vertical Slice (`v0.2.0`, `SPEC-016`–`SPEC-025`)
After `v0.1.0` engineering/product foundation (`SPEC-000`–`SPEC-015`), the earliest usable vertical slice lets a user connect an authorized GitHub repo, upload a PRD/SOW, view discovered components on the Trust Map, and see a **Promise-to-Product** coverage matrix flagging missing/stubbed features.

## 2. Minimum Complete Assurance Workflow — MVP (`v0.3.0`, `SPEC-026`–`SPEC-035`)
Demonstrates the full traceable loop:
**Authorized Repo + Staging Env + Requirements → Discovery & Assurance Graph → Defensive Security (`MOD-06`) + Code Quality (`MOD-07`) + Functional QA (`MOD-08`) + Manual QA (`MOD-09`) → Unified Findings (`MOD-13`) + AI Guidance (`MOD-14`) → Basic Independent Retest (`MOD-16`, `SPEC-033`) → Release Readiness Gate (`MOD-18`) → Evidence Passport v1 (`MOD-19`).**

## 3. Pilot Boundaries (`v0.4.0`–`v0.5.0`, `SPEC-036`–`SPEC-046`)
- **Target Segment:** Software Development Agencies (`B2B-01`) delivering client apps.
- **Added Capabilities:** Digital Twin v2 (`MOD-05`), Modular Test Packs (`MOD-10`), Change Intelligence (`MOD-17`), Automated Independent Regression (`MOD-16`), Signed Evidence Passport v2 (`MOD-19`), Client Acceptance Workspace (`MOD-20`), Software Ownership & Handover (`MOD-21`), Experience Assurance (`MOD-22`), Performance (`MOD-23`), CI/CD Release Gates (`MOD-30`).
- **Pilot Onboarding Criteria:** At least 1 active web/API repository, staging environment with ownership attestation, and 1 requirement document/SOW.
- **Pilot Feedback Process:** Structured post-milestone agency & client reviewer interviews; do **not** claim product-market fit prior to validated pilot retention and sign-off metrics.

## 4. Beta (`v0.6.0`–`v0.8.0`) & Production GA (`v0.9.0`–`v1.0.0`)
- **Beta:** Safe Fix Sandbox (`MOD-15`), Continuous Monitoring (`MOD-24`), AI Governance & Evaluation (`MOD-26`, `MOD-27`), Privacy & Compliance ASVS/GDPR (`MOD-28`, `MOD-29`), Integrations Hub (`MOD-30`), Provider-Independent Billing (`MOD-33`), Platform Admin (`MOD-34`), Enterprise SSO/SCIM (`MOD-35`).
- **GA:** Cost Intelligence (`MOD-25`), SOC 2/ISO Evidence (`MOD-29`), Dedicated-DB Isolation, Custom Policy Engine, Multi-Region Residency (`MOD-35`), Backup/DR Drills (`SPEC-065`), Scale Benchmarks (`SPEC-066`), External Security Review (`SPEC-067`), Production Release (`SPEC-068`–`069`).
