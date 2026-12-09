# AI Gateway Architecture (Diagram 10)

**Requirements:** `SPEC-002-AR-008`, `SPEC-002-AR-018` | **Related ADR:** `ADR-004` (`Proposed`)

```mermaid
flowchart LR
    Caller["Domain Service (MOD-11, 14, 27)"] --> GW["ai_gateway (Single Internal Gateway)"]
    GW --> Classify["Data Classification & Secret Redaction (BR-008)"]
    Classify --> Policy{"Endpoint ZDR & Privacy Verified?"}
    Policy -->|"No (Unverified / Expired DPA)"| FailClosed["Fail Closed (403/503) — Disable Sensitive AI"]
    Policy -->|"Yes + Within Tenant Quota"| Adapter["Thin HTTPX Provider Adapter"]
    Adapter --> Providers["OpenRouter (zdr:true) / OpenAI / Anthropic / Paid Vertex / Local"]
    Providers --> Validate["Pydantic v2 Schema Validation (Untrusted Output)"]
    Validate --> Ledger["OTel + Token/Cost Ledger + Provenance (MOD-26)"]
```

- **Strict Boundaries:** Customer code, PRDs, and LLM responses are treated as **untrusted data** (`BR-013`). Model output never bypasses `policies.py`, never auto-confirms requirements, and never auto-resolves findings (`BR-016`). Deterministic `MockAIProvider` is used in CI.
