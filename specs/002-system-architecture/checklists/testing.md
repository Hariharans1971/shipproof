# SPEC-002 Testing & Quality Architecture Checklist

- [x] All `17` testing categories defined and mapped to `SPEC-002-AR-*` and `SPEC-003`–`066`.
- [x] Mandatory cross-tenant isolation, 11-role RBAC, Alembic up/down, deterministic AI mock, and `axe-core` AA suites specified.
- [x] `INC-001` pre-`main` release-tree comparison and file-omission gates included in `ci-quality-architecture.md`.
- [x] Structural documentation validators (`verify_governance.py`, `verify_spec_001.py`, `verify_spec_002.py`) distinguished from runtime tests.
