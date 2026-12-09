# MOD-29: Compliance Evidence

1. **Module ID & Name:** `MOD-29` — Compliance evidence
2. **Business Objective:** Map Assurance Graph verification evidence to structured control frameworks (OWASP ASVS, GDPR, SOC 2, ISO 27001) to support audits.
3. **Problems Addressed:** Manual screenshotting and evidence gathering before security or compliance audits.
4. **Target Personas:** Independent auditors, enterprise security/compliance teams, release managers.
5. **Scope:** OWASP ASVS & GDPR control mapping (`v0.7.0`), SOC 2 & ISO 27001 evidence packs (`v0.9.0`), auditor-scoped export.
6. **Out-of-Scope:** Acting as an accredited auditor or issuing SOC 2 / ISO certifications.
7. **Core Features:** `MOD-29-FEAT-001` (Control-to-evidence mapper for ASVS/GDPR), `MOD-29-FEAT-002` (SOC 2 & ISO 27001 evidence pack exporter).
8. **Supporting Features:** `MOD-29-FEAT-003` (Control freshness & gap summary).
9. **Stable Feature IDs:** `MOD-29-FEAT-001`–`MOD-29-FEAT-003`.
10. **User Stories:** As an Independent Auditor, I want read-only access to control mappings backed by timestamped, checksummed test/scan evidence.
11. **Functional Requirements:** `SPEC-001-FR-029` — System shall map Assurance Graph artifacts to framework controls with freshness timestamps and export auditor-ready packages with non-certification disclaimers.
12. **Non-Functional Requirements:** `SPEC-001-NFR-011` (Integrity), `SPEC-001-NFR-016` (Auditability).
13. **Business Rules:** `BR-029` (Mapped evidence never implies regulatory certification; stale evidence marks the control `Needs Re-verification`).
14. **Required Inputs:** Framework selection, Assurance Graph evidence (`MOD-05`), privacy readiness (`MOD-28`).
15. **Expected Outputs:** Control matrix, auditor-ready evidence bundle in private S3.
16. **User Workflows:** Select framework → Map controls → Review gaps → Export bundle for `Auditor`.
17. **Conceptual Data Entities:** `ComplianceFramework`, `ControlMapping`, `ComplianceEvidencePack`.
18. **Roles & Permissions:** `Security Reviewer`/`Admin` map & export; `Auditor` read-only.
19. **Dependencies:** `MOD-05`, `MOD-28`, `SPEC-053`, `SPEC-061`.
20. **Failure & Recovery States:** Stale underlying evidence → flag control `Stale` automatically.
21. **Security Requirements:** Read-only `Auditor` isolation; redact secrets in exported packs.
22. **Privacy Requirements:** Tenant-scoped S3 exports with expiring presigned links.
23. **Accessibility Requirements:** Accessible control matrix tables.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD29-01` — ASVS/GDPR mapping reflects live Assurance Graph freshness and includes non-certification disclaimer.
25. **Verification Methods:** `Pytest` control mapping & staleness tests.
26. **Success Metrics:** Audit preparation hours reduced (pilot metric).
27. **Implementation Spec Mapping:** `SPEC-053` (`v0.7.0`), `SPEC-061` (`v0.9.0`).
28. **Release Mapping:** `v0.7.0` (Beta), `v0.9.0` (Pre-GA).
29. **Classification:** **Beta** (`v0.7.0`) + **Long-Term** (`v0.9.0`).
30. **Open Questions:** Initial ASVS Level 1 vs. Level 2 default control set.
