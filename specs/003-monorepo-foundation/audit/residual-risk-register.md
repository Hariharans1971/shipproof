# SPEC-003 Phase E & F: Residual Risk & Verification Gates

| Gate ID | Verification Gate | Owner Task(s) | Current Status (`2026-12-10`) | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `GATE-003-01` | Exact dependency availability | `T05.1`, `T05.2` | **Passed** | `pnpm-lock.yaml` & `uv.lock` resolved cleanly (`setuptools 84.2.1`, `eslint 9.39.5`). |
| `GATE-003-02` | Dependency peer compatibility | `T05.1` | **Passed** | `0` unmet peer warnings (`eslint@9.39.5`, `@vitejs/plugin-react@6.3.1`, `ts@6.0.3`). |
| `GATE-003-03` | Python `3.13` security patch | `T01.1` | **Conditional (Local Dev Only)** | `3.13.15` authorized for local `SPEC-003` dev; production review required in `SPEC-004`/`005`/`068`. |
| `GATE-003-04` | Editable install (`--all-packages`) | `T07.2`, `T12.3` | **Passed** | `setuptools 84.2.1` `package-dir` installed both packages cleanly. |
| `GATE-003-05` | Wheel package isolation (16-pt) | `T12.3` | **Passed** | Wheels exclude `tests/` & `src/`; isolated venv + external `cwd` pass. |
| `GATE-003-06` | ESLint + `eslint-config-next` | `T14.2` | **Passed (EOL Exception)** | `pnpm lint` passed; `eslint@9.39.5` EOL compatibility exception documented (`SPEC-005`/`013` review). |
| `GATE-003-07` | Cross-language OpenAPI/Zod parity | `T12.1` | **Passed** | `tests/test_openapi_zod_parity.py` verified live FastAPI vs Zod + drift detection. |
| `GATE-003-08` | Transitive dependency licenses | `T13.2` | **Passed** | `0` `AGPL`, `GPL`, or `SSPL` packages in Python or JS trees. |
| `GATE-003-09` | Known dependency vulnerabilities | `T13.2` | **Passed** | `pnpm audit` (`0` CVEs) & `pip-audit` (`0` CVEs across 63 PyPI deps). |
| `GATE-003-10` | Turborepo cache correctness (`9` targets) | `T12.4` | **Passed** | `9/9` targets invalidated hashes cleanly. |
| `GATE-003-11` | Windows PS `5.1` + Live Browser | `T11.1`, `T14.1`, `T14.2` | **Partial (Browser Pending)** | PS `5.1` CLI/build/HTTP gates passed; Chrome remote debugging unavailable (`T14.1` browser steps pending). |
| `GATE-003-12` | Linux CI parity (`SPEC-005`) | `SPEC-005` | **Deferred (`SPEC-005`)** | Planned for `SPEC-005` GitHub Actions (`ubuntu-latest`). |
