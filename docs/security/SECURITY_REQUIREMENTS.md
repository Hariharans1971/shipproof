# ShipProof — Security Requirements

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09  
**Baseline:** OWASP ASVS v4.0.3 / v5.0.0 Level 2

---

## 1. Core Security Controls

- **SEC-01 (Backend Authorization):** Enforce authentication and resource-level RBAC on every FastAPI route and Celery task. Never rely solely on frontend checks or PostgreSQL schema separation.
- **SEC-02 (Least Privilege):** Database runtime role (`shipproof_app`) has DML-only privileges; GitHub App requests minimum read scopes; S3 buckets are strictly private.
- **SEC-03 (Untrusted Input Handling):** Uploaded PRDs, repository source code, SARIF files, and LLM outputs are untrusted data. Sanitize/escape all rendered outputs, validate schemas with Pydantic/Zod, and enforce strict prompt-injection boundaries (system prompts separated from untrusted context).
- **SEC-04 (SSRF & Sandbox Isolation):** Playwright and target-URL probes run in isolated worker sandboxes with egress filtering blocking private RFC1918/link-local/cloud metadata (`169.254.169.254`) IPs.
- **SEC-05 (Defensive-Only Assurance):** Prohibit autonomous exploitation, brute-force, or unrestricted live-target attacks. Require explicit target ownership/authorization attestation before dynamic functional QA runs.
- **SEC-06 (Secrets & Credentials):** Never log or store customer env secret values, API keys, or raw JWTs. Encrypt integration tokens (e.g., GitHub installation tokens) with envelope encryption (KMS/Fernet).
- **SEC-07 (Human Approval Gates):** Any candidate fix in the Safe Fix Sandbox, release-gate override, or production deployment requires explicit human approval and audit logging.
- **SEC-08 (Honest Assurance Claims):** Never fabricate assessment results or issue unconditional security guarantees.
