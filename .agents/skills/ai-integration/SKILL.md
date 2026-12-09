---
name: ai-integration
description: Integrate LLM providers through ShipProof's provider-independent AI Gateway with ZDR and prompt-injection defenses.
---

# AI Integration

## 1. Purpose
Route all AI/LLM workloads through a provider-independent gateway enforcing privacy, ZDR, structured outputs, and cost accounting.

## 2. Inputs
- Prompt templates, Pydantic output schemas, tenant budget limits, approved provider list.

## 3. Prerequisites
- `SPEC-020` (AI Gateway Core) and `API_PROVIDER_MATRIX.md`.

## 4. Applicable Specifications
- `SPEC-020`, `SPEC-021`, `SPEC-032`, `SPEC-050`, `SPEC-051`, `SPEC-060`

## 5. Workflow
1. Route calls via `ai_gateway` (OpenRouter `provider.zdr: true`, OpenAI, Anthropic, Paid/Vertex Gemini, or local models).
2. Separate system instructions from untrusted repo/PRD inputs; validate outputs with Pydantic.
3. Emit OpenTelemetry token/cost/latency metrics; use deterministic mocks in CI.

## 6. Restrictions
- Never use free/training-enabled AI tiers; **fail closed** if ZDR/privacy requirements cannot be satisfied; never fabricate AI findings.

## 7. Expected Outputs
- Schema-validated AI responses, OTel usage records, and deterministic CI test fixtures.

## 8. Verification Requirements
- `pytest` mocked AI gateway tests and fail-closed privacy policy tests pass.

## 9. Failure Handling
- Abort LLM request on privacy/ZDR policy failure or schema validation error and log incident.
