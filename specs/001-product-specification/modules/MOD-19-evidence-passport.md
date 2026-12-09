# MOD-19: Evidence Passport

1. **Module ID & Name:** `MOD-19` — Evidence Passport
2. **Business Objective:** Generate a version-specific, portable, tamper-evident release evidence package summarizing scope, coverage, test outcomes, findings, limitations, and approvals.
3. **Problems Addressed:** Lack of standardized proof when handing off software to clients, buyers, or auditors.
4. **Target Personas:** Agencies, founders, software buyers, release managers, auditors, client reviewers.
5. **Scope:** Passport v1 JSON/PDF export (`v0.3.0`), signed/verifiable Passport v2 (`v0.5.0`), sharing links with expiration/revocation/access logs, revision history.
6. **Out-of-Scope:** Representing the Passport as an absolute security or legal certification.
7. **Core Features:** `MOD-19-FEAT-001` (Version-specific Passport v1 JSON/PDF generator), `MOD-19-FEAT-002` (Cryptographic signing & integrity verification v2), `MOD-19-FEAT-003` (Controlled sharing, expiration, revocation & access log).
8. **Supporting Features:** `MOD-19-FEAT-004` (Passport revision comparison).
9. **Stable Feature IDs:** `MOD-19-FEAT-001`–`MOD-19-FEAT-004`.
10. **User Stories:** As an Agency Lead, I want to export a version-specific Evidence Passport for release `v1.0.0` so my client can review verified proof before sign-off.
11. **Functional Requirements:** `SPEC-001-FR-019` — System shall generate immutable, version-specific Evidence Passports containing scope, SHA, coverage, findings, limitations, approvals, freshness, checksums, and non-certification disclaimers.
12. **Non-Functional Requirements:** `SPEC-001-NFR-011` (Integrity), `SPEC-001-NFR-007` (Privacy/redaction).
13. **Business Rules:** `BR-019` (Every Evidence Passport must explicitly state assessment scope, timestamp, limitations, and that it is release evidence—not an absolute security or legal certification).
14. **Required Inputs:** Release candidate (`MOD-18`), Assurance Graph snapshot, approval records.
15. **Expected Outputs:** Immutable Passport artifact in private S3 (JSON/PDF), SHA-256 checksum, share link (optional).
16. **User Workflows:** Evaluate readiness → Generate Passport → Store in S3 → Share/Export → Log access → Revoke/Expire as needed.
17. **Conceptual Data Entities:** `EvidencePassport`, `PassportRevision`, `PassportShareLink`, `PassportAccessLog`.
18. **Roles & Permissions:** `Release Manager`/`Owner`/`Assurance` generate & share; `Client Reviewer`/`Auditor` view/download scoped Passport.
19. **Dependencies:** `MOD-18`, `SPEC-010`, `SPEC-034`, `SPEC-040`.
20. **Failure & Recovery States:** Export generation failure → retry job without corrupting prior revisions.
21. **Security Requirements:** Private S3 + short-lived presigned URLs; share links support expiration & immediate revocation; secret redaction enforced.
22. **Privacy Requirements:** Exclude raw source code and customer secrets from Passport exports.
23. **Accessibility Requirements:** Tagged accessible PDF structure and semantic HTML/JSON views.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD19-01` — Exported Passport includes commit SHA, scope, freshness, limitations, disclaimer, and passes SHA-256 integrity verification.
25. **Verification Methods:** `Pytest` checksum/content tests + PDF generation smoke test.
26. **Success Metrics:** Passports generated per verified release.
27. **Implementation Spec Mapping:** `SPEC-034` (v1), `SPEC-040` (v2).
28. **Release Mapping:** `v0.3.0` (v1), `v0.5.0` (v2).
29. **Classification:** **MVP** (v1) + **Pilot** (v2).
30. **Open Questions:** PDF rendering engine selection (`SPEC-002` / `SPEC-034`).
