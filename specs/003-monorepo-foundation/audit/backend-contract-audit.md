# SPEC-003 Phase C: Backend & Shared API Contract Audit (`FIND-003-11`)

## 1. FastAPI Architecture Audit
- **App Factory & Lifespan:** `create_app()` with `lifespan` context manager; `ApiSettings` (`pydantic-settings`) fails fast on invalid config.
- **Correlation ID Hardening (`FIND-003-11`):** Incoming `X-Correlation-ID` must be validated against `^[A-Za-z0-9._-]{1,64}$`; invalid or oversized headers are replaced with a freshly generated UUIDv4 (prevents log injection and header bloat).
- **Error Envelope & Redaction:** `HTTPException`, `RequestValidationError` (`422`), and unhandled `500` errors all return `ErrorEnvelope` (`code`, `message`, `correlation_id`, `details`) without stack traces or secret values. `structlog` processors redact sensitive keys (`password`, `secret`, `token`, `api_key`, `authorization`).
- **Health Truthfulness:** `GET /api/v1/health` reports **only** `status`, `service`, `version`, `environment` (never fake DB/Valkey/S3 readiness).
- **CORS & OpenAPI:** Explicit `CORS_ORIGINS` list for local `apps/web` (`http://localhost:3000`); OpenAPI 3.1 served at `/openapi.json`.

## 2. Shared API Contract Audit
- **1:1 Parity:** `HealthResponse` / `ErrorEnvelope` (Pydantic v2) match `HealthResponseSchema` / `ErrorEnvelopeSchema` (Zod) in field names, requiredness, enums, and nullability (strict object parsing or intentional `.strip()`).
- **Cross-Language Parity Verification:** `T12.2` requires an executable OpenAPI-to-Zod parity test comparing FastAPI's generated `/openapi.json` component schemas against `@shipproof/contracts` fixtures (distinct from standalone Zod unit tests).
- **Client Resilience:** `@shipproof/api-client` enforces `AbortController` timeout (default `5000ms`), distinguishes `NETWORK_ERROR`, `TIMEOUT_ERROR`, `INVALID_RESPONSE`, and `HTTP_ERROR`, and parses `ErrorEnvelopeSchema` on non-2xx responses.
