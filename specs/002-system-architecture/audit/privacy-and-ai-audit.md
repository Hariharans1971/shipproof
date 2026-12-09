# Privacy, AI Gateway & Defensive Assurance Audit

- **AI Gateway (`ADR-004`, Proposed):** Thin `HTTPX` adapters + Pydantic v2 structured outputs; endpoint-level ZDR/no-training allowlist **fails closed** (`403`/`503`) if unverified (`BR-026`); secret redaction (`BR-008`), untrusted-input isolation (`BR-013`), human approval (`BR-016`, `BR-017`), and deterministic CI mocks verified.
- **Defensive Assurance:** Authorized repos, controlled fixtures, SSRF + target attestation (`BR-005`), isolated worker sandboxes, zero autonomous exploitation, zero absolute security or GDPR/DPDP legal compliance claims (`BR-019`, `BR-028`).
