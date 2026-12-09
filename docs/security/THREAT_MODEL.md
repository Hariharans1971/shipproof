# ShipProof — Threat Model (STRIDE)

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## 1. Key Threat Scenarios & Mitigations

| ID | Category | Threat Scenario | Mitigation |
| :--- | :--- | :--- | :--- |
| **TM-01** | **Cross-Tenant Data Leak** | Pooled DB connection retains previous tenant's `search_path`, or IDOR bypasses tenant check. | `SET LOCAL search_path` inside transaction + explicit `tenant_id` & RBAC check in `policies.py` + mandatory CI cross-tenant isolation tests. |
| **TM-02** | **Indirect Prompt Injection** | Malicious repo `README.md`, code comment, or PRD instructs AI agent to leak system prompts, mark `Critical` findings as `Info`, or exfiltrate data. | Treat all repo/PRD/LLM outputs as untrusted data; separate system instructions; enforce deterministic schema validation (Pydantic); require deterministic gates + human approval for release verdicts. |
| **TM-03** | **SSRF via Target URL QA** | User registers `http://169.254.169.254` or internal VPC IP as staging URL for Playwright QA. | Strict URL scheme allowlist (`https://` in prod), DNS resolution validation blocking RFC1918/loopback/link-local IPs, and network-isolated sandbox egress proxy. |
| **TM-04** | **Malicious File Upload** | Attacker uploads oversized zip bomb, SVG with XSS, or polyglot executable as PRD/evidence. | Strict MIME + magic-byte validation, size caps, private S3 with `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff`. |
| **TM-05** | **Unauthorized Live-Target Abuse** | User uses ShipProof QA runner to stress-test or probe a third-party website they do not own. | Target ownership verification (DNS/meta-tag/GitHub repo link) + rate-limited, non-offensive Playwright flows only. |
| **TM-06** | **Supply Chain / AI Fix Regression** | Automated fix suggestion introduces a security flaw or breaks auth. | Stage fixes only in **Controlled Safe Fix Sandbox** (Beta), require independent regression tests + human PR review before merge. |
