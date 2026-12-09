# ShipProof — Privacy Requirements

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## 1. Data Classification

| Class | Examples | Storage & Handling |
| :--- | :--- | :--- |
| **Public** | Marketing docs, public Trust Passport verification status (if explicitly published by owner) | Standard CDN/web |
| **Confidential (Tenant Business)** | Requirements, findings, Assurance Graph, user emails | Isolated `tenant_<id>` Postgres schema, encrypted at rest |
| **Restricted (Customer IP & Evidence)** | Source code snippets, PRDs/SOWs, Playwright screenshots/traces, Passports | Private S3 with tenant-scoped prefixes, short-lived presigned URLs, ZDR LLM routing |
| **Secrets** | Integration OAuth tokens, webhook secrets, DB credentials | Encrypted at rest via KMS/secrets manager; never logged |

---

## 2. AI & Third-Party Data Boundaries

1. **Zero Training on Customer Data:** All LLM calls containing customer code, PRDs, or findings must route through commercial endpoints with **no-training** guarantees and **Zero Data Retention (ZDR)** enabled where supported (e.g., OpenRouter `provider.zdr: true`, Anthropic/OpenAI ZDR, Vertex AI). Unpaid/free consumer AI tiers are strictly prohibited.
2. **Data Minimization:** Send only necessary file excerpts/AST summaries—not entire repositories—to LLM providers.
3. **Tenant Data Export & Deletion:** Tenants can export all relational + S3 artifacts and trigger full cryptographic/schema deletion (`DROP SCHEMA tenant_<id> CASCADE` + S3 prefix purge).
4. **PII Redaction in Telemetry:** OpenTelemetry traces and structured logs must scrub authorization headers, emails, and prompt bodies by default.
