# SPEC-003: Formal Decisions & Human Approval Record

- **Phase:** `Phase D` (Product Owner Decision Ratification Complete — `2026-12-10`)
- **Authorization Note:** The Product Owner ratified all `12` decisions below subject to their documented conditions. **Phase E application implementation, dependency installation, lockfile generation, and Git integration remain unauthorized until separate explicit approval.**

---

## 1. Ratified Decisions (`PROP-003-01` – `PROP-003-07`)

*(Full rationale, alternatives, and validation criteria are recorded in [phase-d-decision-docket.md](./audit/phase-d-decision-docket.md) and [phase-d-ratification-report.md](./audit/phase-d-ratification-report.md).)*

| ID | Summary | Ratified Resolution & Conditions | Status |
| :--- | :--- | :--- | :--- |
| `PROP-003-01` | Runtime baseline pinning | Node `24` (`24.22.1` candidate) & Python `3.13` (`3.13.17`+ candidate); exact pins required before Phase E; prefer isolated `uv`-managed Python; do not remove system Python. | `Accepted with conditions` |
| `PROP-003-02` | Package manager pinning | `pnpm 10.19.0` & `uv 0.12.4` initial dev candidates; verify compatibility with selected deps; record exact versions; no unnecessary global upgrades. | `Accepted with conditions` |
| `PROP-003-03` | Root `uv` workspace | Single root `pyproject.toml` (`apps/api`, `apps/worker`), one root `uv.lock`, independent distributions, workspace-wide import verification. | `Accepted` |
| `PROP-003-04` | Tailwind v4 & `shadcn` | Tailwind v4 + compatible `shadcn` conventions; minimum UI primitives only; no `shadcn` CLI install unless required; full design system in `SPEC-013`. | `Accepted with conditions` |
| `PROP-003-05` | TypeScript & ESLint pin | **Reject `TypeScript 7.0.2`**. `TypeScript 6.0.3` & `ESLint 10` approved as **candidates only**; require peer, lint, typecheck & `next build` verification. `TS 5.x` / `ESLint 9.x` fallbacks require separate approval. | `Accepted with conditions` |
| `PROP-003-06` | Broker-free worker | Independent broker-free worker (`worker_status()` + config validation); zero Celery/Redis/Valkey/external providers (`SPEC-015` owns real jobs). | `Accepted` |
| `PROP-003-07` | Portable scripts | PS `5.1`-compatible & Linux-compatible task execution using portable Node/Python wrappers, individual exit codes, and failure propagation. | `Accepted` |

---

## 2. Ratified Open Questions (`OQ-003-01` – `OQ-003-05`)

| ID | Question | Ratified Resolution & Conditions | Status |
| :--- | :--- | :--- | :--- |
| `OQ-003-01` | `pnpm` version | Retain `pnpm 10.19.0` subject to `PROP-003-02` conditions; do not upgrade solely because a newer version exists. | `Resolved` |
| `OQ-003-02` | Python package layout | Preserve `apps/api/src/{domains,core,adapters}/` & `apps/worker/src/`; validate Hatchling mapping with full editable/wheel/external-`cwd` matrix (`T12.3`). Stop & present alternatives if it fails. | `Conditionally resolved` |
| `OQ-003-03` | TypeScript compatibility | Apply `PROP-003-05` candidate/fallback policy; do not use `TypeScript 7.0.2`. | `Conditionally resolved` |
| `OQ-003-04` | Shared package exports | Raw TS exports with explicit export maps & Next.js `transpilePackages`; require boundary, typecheck & `next build` checks; not for external publication. | `Resolved` |
| `OQ-003-05` | `import-linter` ownership | Local `import-linter` config & execution in `SPEC-003`; CI enforcement owned by `SPEC-005`. | `Resolved` |

---

## 3. Subsequent Phase E.1 Compatibility Approvals (`2026-12-10`)

- **Blocker 1 (`Option 1A` Approved):** Replaced `hatchling` with **`setuptools>=84.2.1,<85`** (`setuptools.build_meta`, `[tool.setuptools] package-dir`) preserving `apps/api/src/{core,domains,adapters,main.py}` and `apps/worker/src/`. Verified by 16-point editable/wheel/clean-venv isolation tests (`tests/test_python_isolation.py`).
- **Blocker 2 (`Option 2A` Approved):** Replaced `eslint@^10.16.0` with **`eslint@^9.39.5`** (`9.39.5`) for `eslint-config-next@16.5.1` peer compatibility, and updated `@vitejs/plugin-react` to **`^6.3.1`** for `vite@8.4.2`, achieving `0` unmet peer warnings.
- **Python `3.13.15` Conditional Local Retention (`2026-12-10`):** Product Owner authorized conditional retention of isolated `uv`-managed `Python 3.13.15` for local `SPEC-003` development only (**not** approved for production; production runtime review required in `SPEC-004`, `SPEC-005`, `SPEC-068`). System `Python 3.13.1` preserved untouched.
- **ESLint `9.39.5` EOL Compatibility Exception (`2026-12-10`):** Documented in [phase-f1-closure-report.md](./audit/phase-f1-closure-report.md) (`ESLint v9` EOL Aug 6, 2026; `0` CVEs in `pnpm audit`; upgrade trigger: `eslint-config-next` ESLint 10 support; review in `SPEC-005`/`013`).
- **`setuptools==84.2.1` Exact Build Pin (`2026-12-10`):** Pinned `setuptools==84.2.1` in `apps/api/pyproject.toml` and `apps/worker/pyproject.toml` for reproducible isolated wheel builds.
