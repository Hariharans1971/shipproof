# ShipProof — API Provider Matrix (AI & Auth Services)

**Research Date:** 2026-12-09  
**Policy:** Never assume any third-party API is permanently free, and **never assume any API provider guarantees Zero Data Retention (ZDR) across all endpoints, models, or account tiers**. ZDR typically applies only to approved endpoints, specific routing flags, or approved enterprise/organization agreements.

---

## 1. Approved AI Model Providers

| Provider | Role in ShipProof | Pricing Model | Training & Data Retention Policy | ShipProof Governance Rule |
| :--- | :--- | :--- | :--- | :--- |
| **OpenRouter** (`openrouter.ai`) | Multi-provider routing gateway & fallback | Pay-as-you-go raw token pricing + ~5.5% deposit fee | Does not store prompt/response bodies by default; supports `provider.zdr: true` routing filter | **Mandatory:** Set `provider.zdr: true` for all tenant code/spec payloads. |
| **OpenAI API** (`openai.com`) | Complex reasoning, structured extraction | Pay-as-you-go per 1M input/output tokens | API inputs/outputs **not used for training**; default 30-day abuse monitoring; ZDR available on approved endpoints | Use commercial API only; apply for ZDR for Enterprise tier. |
| **Anthropic API** (`anthropic.com`) | Code review, security reasoning, explanations | Pay-as-you-go (Haiku / Sonnet / Opus tiers) | Commercial API **not used for training**; transient processing; org-level ZDR agreements available | Route sensitive code/PRD analysis to Claude API with ZDR agreement for Enterprise. |
| **Google Gemini API (Paid / Vertex AI)** | High-context repo/doc ingestion, multimodal UI | Pay-per-token (Flash / Pro tiers) | **Paid / Vertex AI:** Not used for training; ZDR/regional residency via Vertex. *(Free AI Studio tier trains on data — NEVER use for customer data.)* | **Strictly prohibit** unpaid AI Studio keys; use Paid/Vertex AI only. |
| **Local / Self-Hosted (Ollama / vLLM)** | Air-gapped / privacy-sensitive / dev testing | Compute infrastructure cost only | 100% local; zero external data egress | Supported via OpenAI-compatible base URL in ShipProof AI Gateway. |

---

## 2. Authentication & Infrastructure Providers

| Provider | Service | Pricing & Limits | Privacy & Lock-In Mitigation |
| :--- | :--- | :--- | :--- |
| **Clerk** | User Auth, MFA, Organizations, JWTs | Free up to MAU cap, then per-MAU + Org add-ons | Abstract behind backend `AuthProvider` interface; store internal `users` & `tenants` in PostgreSQL. |
| **S3-Compatible Storage** | AWS S3 / Cloudflare R2 / MinIO (local) | Storage GB + egress + Class A/B ops | Use standard `boto3` S3 API with endpoint override so storage is portable. |
| **GitHub App** | Repo read access & PR status checks | API rate limits per installation | Request minimal read-only `contents` + `checks:write` permissions; never store raw tokens in plaintext. |
