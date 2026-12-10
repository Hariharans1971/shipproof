# SPEC-003 Phase D: Implementation Baseline

- **Baseline Date:** `2026-12-10`
- **Authorization Status:** Phase D Ratified (`SPEC-003` Ready for Phase E Authorization Request — **Implementation Not Yet Authorized**)

---

## 1. Exact Toolchain Candidates & Unresolved Pins

| Tool / Runtime | Supported Range | Exact Candidate Pin | Verification Status |
| :--- | :--- | :--- | :--- |
| **Node.js** | `>=24.22.1 <25` | `24.22.1` (LTS) | Local verified (`24.22.1`); CI/runtime parity open |
| **pnpm** | `10.19.0` | `pnpm@10.19.0` | Local verified (`10.19.0`); peer/lockfile parity open |
| **Python** | `>=3.13,<3.14` | `3.13.17` or `3.13.18` (`uv python install 3.13`) | Local is `3.13.1`; `3.13.17+` provisioning required in `T01.1` |
| **uv** | `>=0.12.4 <0.14` | `0.12.4` | Local verified (`0.12.4`); `--all-packages` sync open |
| **Hatchling** | `>=1.33.0,<2.0` | `1.33.0` (`requires-python >=3.10`, `MIT`) | PyPI verified (`1.33.0`); editable/wheel isolation open |
| **TypeScript** | `>=4.8.4 <6.1.0` | `6.0.3` (`~6.0.3`, candidate only; `7.0.2` rejected) | Registry verified; `^5.8.0` fallback requires approval |
| **ESLint** | `>=9.0.0` | `10.16.0` (`^10.16.0`, candidate only) | Registry verified; `9.x` fallback requires approval |

## 2. Recommended Phase E Execution Batches (Once Authorized)
1. **Batch E1 (`T01`–`T04`):** Toolchain prep (`T01.1`, `T01.2`), root manifests (`T02`), TS/ESLint manifests (`T03`), Python workspace/app/package manifests (`T04`).
2. **Batch E2 (`T05`):** Initial lockfile resolution (`pnpm install`, `uv lock`, `uv sync --locked --all-packages --no-install-workspace`).
3. **Batch E3 (`T06`–`T10`):** Source implementation (`@shipproof/contracts`, `apps/api`, `apps/worker` + `uv sync --locked --all-packages` workspace install in `T07.2`, `@shipproof/api-client`, `@shipproof/ui`, `apps/web`).
4. **Batch E4 (`T11`–`T13`):** Turborepo integration (`T11`), automated/parity/16-point isolation/cache tests (`T12`), final lockfile reconciliation & `pnpm audit` / `pip-audit` (`T13`).
5. **Batch E5 (`T14`–`T16`):** 10-step live Walking Skeleton & build gates (`T14`), governance/completeness checks (`T15`), final review & Phase G merge request (`T16`).
