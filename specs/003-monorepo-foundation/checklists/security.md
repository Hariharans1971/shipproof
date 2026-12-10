# SPEC-003 Checklist: Security & Supply Chain

- [x] Zero committed secrets; `.env.example` templates planned with safe non-secret defaults (`SPEC-003-NFR-005`).
- [x] Standard error envelope omits stack traces and internal secrets (`contracts/error-contract.md`).
- [x] Python `3.13.1` -> `3.13.17+` security patch upgrade planned in `T01.1` before Phase E lockfile generation.
- [x] `pnpm install --frozen-lockfile`, `uv sync --frozen`, `pnpm audit`, `pip-audit`, and transitive license checks planned in `T13.1`–`T13.3`.
- [x] Direct dependency licenses verified permissive (`0` AGPL/GPL/SSPL); transitive review explicitly deferred to Phase E/F lockfile resolution.
