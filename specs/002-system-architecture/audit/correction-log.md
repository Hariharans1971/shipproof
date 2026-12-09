# SPEC-002 Phase C: Correction Log

1. **`AUD-002` / `AUD-005`:** Created `traceability/fr-individual-traceability.md` mapping all `122` `SPEC-001-FR-001`–`122` individually (`100%`), linked from `requirement-architecture-matrix.md`.
2. **`AUD-002`:** Upgraded `scripts/verify_spec_002.py` to validate all `122` FRs individually, `AR→AC` coverage, column-1 downstream spec coverage (`SPEC-003`–`069`), version parity, `ARCH-RISK-*` refs, `ADR-*` refs/statuses, and `SPEC-001` invariants.
3. **`AUD-002`:** Created `scripts/test_spec_002_validators.py` with `1` positive-control + `20` negative-fixture tests.
4. **`AUD-003`:** Updated `architecture/monorepo-architecture.md` with explicit `apps/api/src/domains/` vs `app/modules/` rationale, `main.py`, `alembic/`, worker, Docker, and `packages/api-client/` paths.
5. **`AUD-004`:** Updated `architecture/multi-tenant-architecture.md` with `shipproof_app` residual risk, `tenant:{tenant_id}:` Valkey key prefix, and mandatory negative isolation tests for `SPEC-006`/`007`/`009`/`010`.
6. **`AUD-008`:** Updated `architecture/commercial-architecture.md` separating `BR-004`/`033` from provisional `80%`/`100%` policies and Clerk guest MAU uncertainty.
7. **`AUD-010`:** Expanded `research/architecture-risk-register.md` from `7` to `16` risks (`ARCH-RISK-001`–`016`) with owners, mitigations, and residual risks.
8. **`AUD-006`:** Authored `audit/phase-d-decision-docket.md` covering all `14` Phase D decisions with classification, owners, acceptance & reversal conditions.
9. **Phase C.1 Reconciliation:** Verified `SPECIFICATION_REGISTER.md` vs `d4db89c`/`fe0206b` history, added semantic ownership checks to `verify_spec_002.py` + `5` negative fixtures (`26/26` total), clarified `shipproof_app` isolation & `11`-capability object storage matrix, and authored `audit/phase-c1-reconciliation-report.md`.
