# Contract: Standard API Error Envelope

- **Owner:** `apps/api` (`core/errors.py`) & `packages/contracts`
- **Reference:** `SPEC-002` `SPEC-002-AR-011`, [error-contracts.md](../../002-system-architecture/contracts/error-contracts.md)

## 1. JSON Envelope Schema
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Human-readable error summary",
    "correlation_id": "00000000-0000-0000-0000-000000000000",
    "details": []
  }
}
```

## 2. Rules
- All FastAPI `HTTPException`, `RequestValidationError`, and unhandled `500` errors return this envelope with `X-Correlation-ID`.
- Incoming `X-Correlation-ID` headers are validated against `^[A-Za-z0-9._-]{1,64}$`; invalid or oversized headers are replaced with a newly generated UUIDv4.
- Internal stack traces and secrets are never exposed in `message` or `details`; `structlog` processors redact sensitive keys (`password`, `secret`, `token`, `api_key`, `authorization`).
- `@shipproof/contracts` exports `ErrorEnvelopeSchema` (Zod) matching this structure.
