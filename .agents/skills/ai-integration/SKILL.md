---
name: ai-integration
description: Integrate LLM providers through ShipProof's provider-independent AI Gateway with ZDR and prompt-injection defenses.
---

# AI Integration Skill

## Rules
1. Route all LLM calls through `ai_gateway` (supporting OpenRouter ZDR, OpenAI, Anthropic, Paid/Vertex Gemini, local models).
2. Never use free/unpaid AI endpoints that train on customer data; enforce `provider.zdr: true` where supported.
3. Separate system instructions from untrusted repo/PRD inputs; validate all structured outputs with Pydantic.
4. Track token usage, latency, and cost per tenant via OpenTelemetry and the AI usage ledger; mock all LLM calls in CI.
