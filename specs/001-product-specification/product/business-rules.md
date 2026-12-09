# SPEC-001: Business Rules (`BR-001` – `BR-035`)

| Rule ID | Module(s) | Business Rule Statement |
| :--- | :--- | :--- |
| `BR-001` | `MOD-01` | Every authenticated action must resolve to a verified internal user ID via server-side token validation. |
| `BR-002` | `MOD-01` | Deleted user accounts must immediately revoke all active sessions and API tokens. |
| `BR-003` | `MOD-02` | Every active workspace must maintain at least one `Tenant Owner`. |
| `BR-004` | `MOD-02`, `MOD-33` | `Client Reviewer` guest accounts do not consume paid developer seats; they are project-scoped with configurable limits, expiration, and revocation. |
| `BR-005` | `MOD-03` | Active functional QA is blocked until the target environment URL passes SSRF validation and explicit ownership attestation. |
| `BR-006` | `MOD-04` | Inferred architecture components must be labeled `Inferred` and never presented as verified facts. |
| `BR-007` | `MOD-05`, `MOD-17` | Relevant code, config, requirement, or environment changes invalidate affected evidence to `Stale`; unknown change impact never counts as `Fresh`. |
| `BR-008` | `MOD-06` | Detected secret values must be redacted/masked immediately and never stored or exported in plaintext. |
| `BR-009` | `MOD-07` | Code quality metrics must cite exact file paths, line counts, and configured thresholds. |
| `BR-010` | `MOD-08` | Functional QA executes only in isolated sandboxes against attested staging/preview URLs or explicitly authorized targets. |
| `BR-011` | `MOD-09` | Failed manual QA steps automatically generate or link a Unified Finding in `MOD-13`. |
| `BR-012` | `MOD-10` | Modular test packs must declare required synthetic fixtures and prerequisites before execution. |
| `BR-013` | `MOD-11` | AI-extracted requirements remain `Draft`/`Pending Review` until confirmed by an authorized user; uploaded doc text never overrides system instructions. |
| `BR-014` | `MOD-12` | Existence of source code alone never qualifies a requirement as `Implemented and verified`; runtime/test evidence is required. `Not applicable` requires written justification. |
| `BR-015` | `MOD-13`, `MOD-16` | A finding may transition to `Verified Fixed` only after independent verification evidence on a newer revision; `Accepted Exception` requires approver, rationale, and expiration. |
| `BR-016` | `MOD-14` | AI remediation guidance is never a verified fix and cannot auto-resolve a finding. |
| `BR-017` | `MOD-15` | No sandbox patch may be exported as a PR or merged without passing `MOD-16` independent verification and explicit human approval. |
| `BR-018` | `MOD-18` | Stale, missing, or inconclusive evidence prevents a `Ready` verdict (yielding `Insufficient evidence` or `Not ready`); readiness never implies guaranteed security or compliance. |
| `BR-019` | `MOD-19` | Every Evidence Passport must state scope, commit SHA, timestamp, freshness, limitations, and that it is release evidence—not an absolute security or legal certification. |
| `BR-020` | `MOD-20` | Client acceptance records milestone sign-off, never legal certification. |
| `BR-021` | `MOD-21` | ShipProof never automatically transfers external ownership, credentials, or production access; all external transfers require human attestation. |
| `BR-022` | `MOD-22` | Automated `axe-core` passes never claim full legal WCAG/ADA compliance without manual assistive-tech verification. |
| `BR-023` | `MOD-23` | Lighthouse scores must record environment conditions; single-run scores are advisory unless budgeted. |
| `BR-024` | `MOD-24` | Continuous monitoring requires explicit target authorization and obeys tier frequency caps. |
| `BR-025` | `MOD-25` | Cost projections must state volume assumptions and never be presented as guaranteed cloud bills. |
| `BR-026` | `MOD-26` | Never assume any AI provider guarantees zero retention across all endpoints; fail closed if endpoint ZDR/no-training policy is unverified. |
| `BR-027` | `MOD-27` | AI eval judge scores are advisory and must be paired with deterministic assertions. |
| `BR-028` | `MOD-28` | Never claim legal/regulatory compliance (GDPR, DPDP, CCPA) solely from readiness checks. |
| `BR-029` | `MOD-29` | Stale underlying evidence automatically marks mapped compliance controls `Needs Re-verification`. |
| `BR-030` | `MOD-30` | Integration tokens must be encrypted at rest and least-privilege scoped; revoking an integration halts sync immediately. |
| `BR-031` | `MOD-31` | Reports must enforce project-level RBAC so scoped users never see unauthorized project metrics. |
| `BR-032` | `MOD-32` | External email/webhook notifications must never include raw source code, secrets, or unauthenticated artifact links. |
| `BR-033` | `MOD-33` | Quota exhaustion blocks new metered runs gracefully while preserving read access to existing evidence. |
| `BR-034` | `MOD-34` | `Platform Administrator` role does not automatically grant read access to customer repositories, findings, or private S3 artifacts. |
| `BR-035` | `MOD-35` | SCIM user deprovisioning must immediately revoke active sessions and API access. |
