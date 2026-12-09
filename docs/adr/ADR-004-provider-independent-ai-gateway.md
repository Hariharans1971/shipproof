# ADR-004: Provider-Independent AI Gateway with Zero Data Retention Enforcement

- **Status:** Accepted — `DEC-07` Accepted (`SPEC-002` Phase D, Product Owner Authorization `2026-12-09`)
- **Implementation Refinement:** Internal `HTTPX`-based provider adapters + Pydantic v2 structured outputs (simplified from LiteLLM proxy); fail-closed ZDR/endpoint allowlists, secret redaction, deterministic local mocks, and human approval gates (`SPEC-020`, `SPEC-050`).
- **Date:** 2026-12-09
- **Deciders:** AI Engineer, Application Security Architect

## Context

Customer source code, PRDs, and findings are highly sensitive. Relying on a single LLM provider creates availability, cost, and privacy risks.

## Decision

Route all AI calls through an internal `ai_gateway` module supporting OpenRouter (`provider.zdr: true`), OpenAI API, Anthropic API, Google Gemini (Paid/Vertex AI only — never free AI Studio), and local OpenAI-compatible models (Ollama/vLLM). **Important:** No provider guarantees Zero Data Retention across all endpoints, models, or account tiers; the gateway must enforce endpoint/tier allowlists, treat all AI inputs/outputs as untrusted data, and log token/cost accounting via OpenTelemetry.

## Consequences

- **Positive:** Model portability, cost optimization via tiered routing, strict ZDR compliance.
- **Negative:** Must maintain structured output schemas (Pydantic) that work reliably across multiple model families.
