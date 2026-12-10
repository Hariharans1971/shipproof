# Risk Register (`SPEC-003` Phase A)

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy | Owner / Spec |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `RISK-003-01` | **TypeScript `7.0.2` vs `5.x` / ESLint `10.16.0` peer dependency mismatch** with `eslint-config-next` (`Next.js 16.5.1`) | Medium | Medium | Test exact peer resolution during `SPEC-003` Phase C; fall back to latest `typescript@5.x` / `eslint@9.x` if `eslint-config-next` blocks `7.0`/`10.x`. | `SPEC-003` Phase B/C |
| `RISK-003-02` | **Zod `4.6.7` breaking API changes** vs v3 patterns in `shadcn`/`react-hook-form` ecosystems | Low | Medium | Keep `SPEC-003` Zod schemas minimal (`HealthResponseSchema`, `EnvSchema`); verify `@hookform/resolvers` compatibility in `SPEC-013`. | `SPEC-003` / `SPEC-013` |
| `RISK-003-03` | **Windows PowerShell 5.1 shell incompatibilities** (`&&`, `rm -rf`, POSIX paths) in `package.json` / `turbo.json` | High | Medium | Prohibit bash-only syntax in workspace scripts; use Node/Python cross-platform scripts. | `SPEC-003` |
| `RISK-003-04` | **Multiple local `python.exe` installations** (`C:\Python313`, `AppData\Local\Python`, `WindowsApps`) causing wrong interpreter selection | Medium | Low | Always invoke Python via `uv run` inside root `.venv/` (`>=3.13,<3.14`). | `SPEC-003` |
| `RISK-003-05` | **`pnpm` `10.19.0` vs `12.28.0` / `uv` `0.12.4` vs `0.13.13` drift** between local Windows and GitHub Actions (`SPEC-005`) | Medium | Low | Pin `packageManager` in `package.json` and document minimum/recommended `uv` version in `CONTRIBUTING.md`. | `SPEC-003` / `SPEC-005` |
| `RISK-003-06` | **`.gitignore` runtime-cache patterns accidentally hiding `specs/` or `docs/`** | Low | High | Keep exclusions rooted (`/data/`, `.turbo/`, `.venv/`) and verify with `verify_repo_completeness.py`. | `SPEC-003` |
| `RISK-003-07` | **WSL Ubuntu absent locally** prevents local Linux bash testing outside Docker | Low | Low | Rely on cross-platform Node/Python scripts in `SPEC-003` and Docker (`SPEC-004`) / GitHub Actions (`SPEC-005`) for Linux verification. | `SPEC-004` / `SPEC-005` |
