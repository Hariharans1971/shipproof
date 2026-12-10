# Contract: Foundation Health API (`GET /api/v1/health`)

- **Owner:** `apps/api` (`domains/health/`)
- **Consumer:** `packages/api-client` -> `apps/web`
- **Requirement:** `SPEC-003-FR-006`, `SPEC-003-FR-012`

## 1. Endpoint Specification

- **Method & Path:** `GET /api/v1/health`
- **Response Status:** `200 OK`
- **Response Headers:** `Content-Type: application/json`, `X-Correlation-ID: <uuid-or-propagated-id>`

### Response Payload (`HealthResponse`)
```json
{
  "status": "ok",
  "service": "shipproof-api",
  "version": "0.1.0",
  "environment": "development"
}
```

## 2. Rules & Invariants
1. Reports **only** actual foundation API state (`status`: `"ok"`).
2. Must **not** include fabricated `database`, `redis`/`valkey`, `s3`, or `ai_gateway` readiness flags in `SPEC-003`.
3. Python `HealthResponse` (Pydantic v2) and `@shipproof/contracts` `HealthResponseSchema` (Zod) must stay 1:1 aligned and be verified against FastAPI `/openapi.json`.
