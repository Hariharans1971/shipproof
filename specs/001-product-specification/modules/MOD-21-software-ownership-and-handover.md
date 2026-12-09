# MOD-21: Software Ownership and Handover

1. **Module ID & Name:** `MOD-21` — Software ownership and handover
2. **Business Objective:** Guide agencies, freelancers, and buyers through a structured handover checklist covering documentation, dependencies/licenses, environment inventories, and responsibility sign-off.
3. **Problems Addressed:** Post-handover lock-in, missing documentation, unrotated contractor credentials, and unclear operational ownership.
4. **Target Personas:** Agencies, freelancers, software buyers, founders.
5. **Scope:** Handover checklist, documentation delivery bundle, license/dependency summary, responsibility transfer records, handover history.
6. **Out-of-Scope:** Automatically transferring domain registrars, cloud accounts, GitHub org ownership, or raw production secrets.
7. **Core Features:** `MOD-21-FEAT-001` (Structured handover checklist), `MOD-21-FEAT-002` (Documentation & inventory handover bundle), `MOD-21-FEAT-003` (Ownership & responsibility sign-off record).
8. **Supporting Features:** `MOD-21-FEAT-004` (Secret-rotation attestation reminder).
9. **Stable Feature IDs:** `MOD-21-FEAT-001`–`MOD-21-FEAT-004`.
10. **User Stories:** As a Software Buyer, I want a verified handover checklist confirming docs, licenses, env variable keys (not values), and repo access are delivered before final payment.
11. **Functional Requirements:** `SPEC-001-FR-021` — System shall track handover checklist items, require explicit human attestation for external transfers (repo, cloud, secret rotation), and archive an immutable handover record.
12. **Non-Functional Requirements:** `SPEC-001-NFR-006` (No secret storage), `SPEC-001-NFR-016` (Auditability).
13. **Business Rules:** `BR-021` (ShipProof never automatically transfers external ownership, credentials, or production access; all external transfers require human attestation).
14. **Required Inputs:** Handover checklist completions, uploaded architecture/runbook docs, attestations.
15. **Expected Outputs:** Completed `HandoverPackage` record, archived Evidence Passport link.
16. **User Workflows:** Complete acceptance (`MOD-20`) → Complete handover checklist → Upload docs & attest secret rotation → Buyer confirms receipt.
17. **Conceptual Data Entities:** `HandoverChecklist`, `HandoverItem`, `OwnershipRecord`.
18. **Roles & Permissions:** `Owner`/`PM` prepare handover; `Client Reviewer`/`Buyer` confirms receipt.
19. **Dependencies:** `MOD-19`, `MOD-20`, `SPEC-042`.
20. **Failure & Recovery States:** Incomplete mandatory item → handover marked `Incomplete`, blocks final handover sign-off.
21. **Security Requirements:** Never store plaintext API keys, passwords, or `.env` values in handover docs.
22. **Privacy Requirements:** Store handover attachments in private tenant S3 with retention controls.
23. **Accessibility Requirements:** Accessible checklist and attachment upload controls.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD21-01` — Handover sign-off is blocked until all mandatory checklist items are evidenced/attested and no raw secrets are stored.
25. **Verification Methods:** `Playwright` handover E2E + `Pytest` validation tests.
26. **Success Metrics:** % of agency pilot projects completing structured handover.
27. **Implementation Spec Mapping:** `SPEC-042`.
28. **Release Mapping:** `v0.5.0`.
29. **Classification:** **Pilot**.
30. **Open Questions:** Standard handover template variants (web SaaS vs. API service).
