# Module Boundaries & Dependency Direction

**Requirements:** `SPEC-002-AR-001`, `SPEC-002-AR-002`

## 1. Strict Layered Dependency Rule (Inside Each Domain)

`router.py` → `service.py` → `repository.py` → `models.py`
- `policies.py` is invoked by `router.py` / `service.py` before any tenant/resource mutation or read.
- `schemas.py` and `exceptions.py` are pure data/error definitions with zero DB or HTTP side effects.
- `service.py` never imports FastAPI `Request`/`Response` or external vendor SDKs directly.

## 2. Cross-Domain Dependency Rule

- **Allowed:** Domain `A` calls Domain `B`'s public `service` interface or emits an internal `events.py` domain event.
- **Prohibited:** Domain `A` must **never** directly import Domain `B`'s `repository.py` or `models.py` for cross-domain writes, and circular domain imports (`A ↔ B`) are blocked in CI via `import-linter` (`SPEC-005`).
- **Separated Proposer vs. Validator (`SPEC-002-AR-022`):** `ai_guidance` (`MOD-14`) and `fix_sandbox` (`MOD-15`) cannot directly transition findings to `Verified Fixed` or mark patches verified; only `independent_verification` (`MOD-16`) owns verification state transitions.
