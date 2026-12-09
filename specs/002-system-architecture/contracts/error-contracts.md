# Standardized Error Contracts

**Requirements:** `SPEC-002-AR-011`, `SPEC-002-AR-013`

## 1. Canonical Error Envelope

```json
{
  "error": {
    "code": "TENANT_ACCESS_DENIED",
    "message": "You do not have permission to access this resource.",
    "correlation_id": "01J...",
    "details": []
  }
}
```

## 2. Canonical HTTP Status Mapping

| HTTP Status | Error Code Pattern | Usage & Security Rule |
| :---: | :--- | :--- |
| `400` / `422` | `VALIDATION_ERROR`, `SSRF_TARGET_BLOCKED` | Malformed input, missing `Not applicable` rationale, SSRF target (`SPEC-001-AC-009`) |
| `401` | `UNAUTHENTICATED`, `TOKEN_EXPIRED` | Missing, malformed, or expired Bearer JWT (`BR-001`) |
| `403` | `FORBIDDEN`, `TARGET_UNATTESTED`, `ZDR_POLICY_UNVERIFIED` | Server-side RBAC denial, expired invite, unattested QA, fail-closed ZDR (`BR-005`, `BR-026`) |
| `404` | `RESOURCE_NOT_FOUND` | Missing or cross-tenant resource (prevents tenant enumeration) |
| `409` | `CONFLICT`, `VERIFICATION_REQUIRED` | Duplicate slug, direct `Verified Fixed` without `MOD-16` (`BR-015`), checksum mismatch |
| `402` / `429` | `QUOTA_EXHAUSTED`, `RATE_LIMITED` | `100%` tier quota hit (read access preserved, `BR-033`) or rate limit |
| `500` / `503` | `INTERNAL_ERROR`, `AI_PROVIDER_UNAVAILABLE` | Never expose stack traces, SQL, or secrets; always include `correlation_id` |
