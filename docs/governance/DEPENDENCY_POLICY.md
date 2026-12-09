# ShipProof — Dependency & License Policy

**Governing Constitution:** [`.specify/memory/constitution.md`](../../.specify/memory/constitution.md)  
**License Register:** [`LICENSE_REGISTER.md`](../research/LICENSE_REGISTER.md)  
**Last Updated:** 2026-12-09

---

## 1. Dependency Approval Rules

1. **License Check Required:** Every new package or container image must be checked against [`LICENSE_REGISTER.md`](../research/LICENSE_REGISTER.md) before adoption.
   - **Preferred:** MIT, Apache-2.0, BSD-2/3-Clause, ISC, PostgreSQL License.
   - **Conditional (Unmodified External Dep Only):** LGPL-3.0 (`psycopg`), MPL-2.0 (`axe-core`).
   - **Prohibited in ShipProof Source:** AGPL-3.0, GPL, SSPL, or unverified source-available licenses (e.g., do not copy `calcom/cal.com`, avoid Redis 7.4+ SSPL/AGPLv3 in favor of Valkey BSD-3-Clause, avoid archived MinIO Community in favor of SeaweedFS/RustFS Apache-2.0).
2. **Vulnerability & Lockfile Hygiene:** Pin versions via `pnpm-lock.yaml` and `uv.lock`; run `pip-audit` and `pnpm audit` in CI.
3. **No Unverified Scripts:** Never install untrusted third-party skills or execute unverified remote `curl | bash` scripts.
4. **Provisional Stack Rule:** Major stack selections remain **Proposed** until validated in `SPEC-002: System Architecture`.
