# SPEC-002 Phase A.1: Simplified AI Gateway Architecture (`ADR-004` Proposed)

**Simplification Decision (Phase A.1):** Avoid overlapping orchestration frameworks (`LiteLLM` proxy + `Pydantic AI` + direct SDKs). For initial MVP (`SPEC-020`), use **internal `HTTPX`-based provider adapters + Pydantic v2 structured output validation** inside `apps/api/src/domains/ai_gateway/`. Re-evaluate `Pydantic AI` (`MIT`) specifically for `MOD-27` target AI evaluations (`SPEC-051`) without adding LiteLLM enterprise proxy dependencies. `ADR-004` remains **`Proposed`**.

## 1. Adapter Comparison

| Option | Pros | Cons | Phase A.1 Recommendation |
| :--- | :--- | :--- | :--- |
| **Internal `HTTPX` Adapters + Pydantic v2** | Minimal dependencies, full control over ZDR headers (`provider.zdr: true`), timeouts, redaction, and OTel | Must maintain 4–5 small provider adapters (OpenRouter, OpenAI, Anthropic, Vertex/Gemini, Ollama) | **Primary Choice (`SPEC-020`)** |
| **LiteLLM (core `MIT`)** | Broad provider coverage | Heavy dependency tree, rapid churn, commercial enterprise proxy features | **Deferred / Not Needed for MVP** |
| **Pydantic AI (`MIT`)** | Clean typed agents & `pydantic-evals` | Extra abstraction over simple gateway calls | **Candidate for `MOD-27` (`SPEC-051`) only** |
| **Direct Vendor SDKs** | Official types | Multi-SDK bloat and inconsistent retry/OTel hooks | **Avoid** (use unified `HTTPX` interface) |

## 2. Mandatory Gateway Contracts & Privacy Controls

1. **Provider Interface & Model Registry:** `AIProviderAdapter.complete(request, response_schema)` backed by a static/DB `ModelRegistry` tagging each `(provider, model, endpoint)` with `zdr_verified`, `training_disabled`, `cost_per_1m_in/out`, and `max_context`.
2. **Data Classification & Redaction:** Classify inputs (`public`, `tenant_internal`, `restricted_secret`); run secret redaction (`BR-008`) and prompt-injection delimiters (`BR-013`) before egress.
3. **Endpoint-Specific Privacy Policies (Fail Closed):** Distinguish public marketing/policy pages from contractual/verified ZDR guarantees. **If no approved endpoint satisfies the tenant's required privacy/ZDR policy, sensitive AI processing MUST remain disabled (fail closed `403`/`503`, `BR-026`).**
4. **Usage Accounting, Cost Budgets & Fallback:** Atomic token/cost ledger per tenant (`SPEC-001-NFR-015`), hard `100%` quota block preserving read access (`BR-033`), and deterministic fallback only across equally ZDR-verified endpoints.
5. **Prompt Versioning & Human Approval:** Versioned prompt templates (`prompt_id`, `semver`), Pydantic v2 output validation, and strict human approval boundaries (`BR-013`, `BR-016`, `BR-017`).
