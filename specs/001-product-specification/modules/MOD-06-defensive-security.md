# MOD-06: Defensive Security

1. **Module ID & Name:** `MOD-06` — Defensive security
2. **Business Objective:** Assess application security posture using defensive static analysis, dependency/license checks, secret detection with redaction, configuration checks, and approved assessment imports.
3. **Problems Addressed:** Hardcoded secrets, vulnerable dependencies, insecure defaults, and copyleft license surprises in AI/human code.
4. **Target Personas:** Security reviewers, developers, buyers, enterprises, founders.
5. **Scope:** Defensive SAST, SCA/CVE & license checks, redacted secret detection, config/IaC checks, SARIF/OSSF Scorecard imports.
6. **Out-of-Scope:** Autonomous exploitation, offensive payload generation, or unrestricted live-target pentesting.
7. **Core Features:** `MOD-06-FEAT-001` (Defensive SAST & config checks), `MOD-06-FEAT-002` (Dependency & OSS license audit), `MOD-06-FEAT-003` (Redacted secret detection & SARIF import).
8. **Supporting Features:** `MOD-06-FEAT-004` (OWASP ASVS baseline mapping).
9. **Stable Feature IDs:** `MOD-06-FEAT-001`–`MOD-06-FEAT-004`.
10. **User Stories:** As a Security Reviewer, I want dependency CVEs, copyleft licenses, and redacted secret exposures surfaced as normalized findings without running offensive attacks.
11. **Functional Requirements:** `SPEC-001-FR-006` — System shall run defensive static/dependency/config checks and redact any detected secret values before storing or displaying findings.
12. **Non-Functional Requirements:** `SPEC-001-NFR-006` (Security), `SPEC-001-NFR-007` (Privacy/redaction).
13. **Business Rules:** `BR-008` (Detected secret values must be masked/redacted immediately; never stored in plaintext logs or reports).
14. **Required Inputs:** Repository snapshot, lockfiles, approved SARIF files.
15. **Expected Outputs:** Normalized security findings (`MOD-13`), SBOM/license summary, ASVS checklist state.
16. **User Workflows:** Trigger security scan → Run isolated analyzers → Redact secrets → Normalize into Unified Findings.
17. **Conceptual Data Entities:** `SecurityScanRun`, `VulnerabilityFinding`, `LicenseFinding`, `SecretExposure`.
18. **Roles & Permissions:** `Security Reviewer`/`Developer` run & triage; `Client Reviewer` sees only approved summary.
19. **Dependencies:** `MOD-04`, `MOD-13`, `SPEC-026`, `SPEC-027`.
20. **Failure & Recovery States:** Scanner timeout/crash → partial scan status with failed analyzer logged.
21. **Security Requirements:** Isolated sandbox execution; no outbound network access during static scans except CVE DB lookups.
22. **Privacy Requirements:** Never expose raw secret values or full proprietary files in exports.
23. **Accessibility Requirements:** Severity/confidence badges use text + icon + color (never color alone).
24. **Acceptance Criteria:** `SPEC-001-AC-MOD06-01` — Synthetic secret fixtures are detected and masked (`****`) in DB, UI, and Passport exports.
25. **Verification Methods:** `Pytest` SARIF/secret-redaction/CVE fixture tests.
26. **Success Metrics:** 0 unredacted secrets persisted in findings/reports.
27. **Implementation Spec Mapping:** `SPEC-026`, `SPEC-027`, `SPEC-067`.
28. **Release Mapping:** `v0.3.0` (Core), `v0.9.0` (External Readiness).
29. **Classification:** **MVP** (`v0.3.0`).
30. **Open Questions:** Exact SARIF tool version matrix for third-party imports.
