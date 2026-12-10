# License Review (`SPEC-003` Phase A)

- **Governing Policy:** [LICENSE_REGISTER.md](../../../docs/research/LICENSE_REGISTER.md) and Engineering Constitution Principle 24.
- **Rule:** Avoid AGPL/SSPL in ShipProof proprietary source; weak/file-level copyleft (`LGPL-3.0-only`, `MPL-2.0`) permitted only as unmodified external packages where explicitly approved.

| Category | Packages | License | Status | Obligations / Notes |
| :--- | :--- | :--- | :--- | :--- |
| **JS/TS Core & Tooling** | `turbo`, `pnpm`, `next`, `react`, `react-dom`, `tailwindcss`, `shadcn`, `zod`, `eslint`, `prettier`, `vitest`, `@testing-library/react` | **MIT** | **Approved** | Retain copyright/license notices in distributions. |
| **JS/TS Apache-2.0** | `typescript`, `playwright` | **Apache-2.0** | **Approved** | Patent grant included; retain NOTICE/license. |
| **Icons** | `lucide-react` | **ISC** | **Approved** | Permissive (MIT-equivalent); retain copyright/permission notice. |
| **Python Core & Tooling** | `fastapi`, `pydantic`, `pydantic-settings`, `pytest`, `ruff`, `mypy` | **MIT** | **Approved** | Retain copyright/license notices. |
| **Python BSD** | `uvicorn`, `httpx`, `import-linter` | **BSD-3-Clause** / **BSD-2-Clause** | **Approved** | Permissive; retain copyright/disclaimer. |
| **Python Dual-Licensed** | `uv`, `structlog` | **Apache-2.0 OR MIT** | **Approved** | Select Apache-2.0 or MIT. |
| **Python Test / Audit** | `pytest-asyncio`, `pip-audit` | **Apache-2.0** | **Approved** | Permissive; retain NOTICE. |
| **Python Runtime** | `Python 3.13` | **PSF-2.0** | **Approved** | Permissive Python Software Foundation License. |
| **Deferred Copyleft Boundaries** | `psycopg` (`LGPL-3.0-only`), `axe-core` (`MPL-2.0`) | **Weak / File Copyleft** | **Approved Unmodified (`SPEC-006`/`043`)** | Not installed in `SPEC-003`. Must remain unmodified external packages. |

**Direct Dependency Result:** `0` AGPL, GPL, or SSPL direct dependencies in `SPEC-003`.

## Transitive Dependency & Security Audit Limitations

- **Direct vs. Transitive:** The table above covers **direct** `SPEC-003` dependencies only. Full **transitive** dependency licenses cannot be verified until `pnpm-lock.yaml` and `uv.lock` are resolved during implementation (`Phase C`).
- **Planned Audits:** Full transitive license scanning and vulnerability audits (`pnpm audit`, `pip-audit`) will execute after lockfile resolution (`SPEC-003` Phase C / `SPEC-005` CI gates). No external live-target security testing is authorized.
