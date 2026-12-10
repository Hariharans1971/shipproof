# SPEC-005: Toolchain Compatibility Matrix

| Tool | Windows Local (`SPEC-003`/`004`) | Linux Container (`SPEC-004`) | Target CI Pin (`SPEC-005`) | Source of Truth |
| :--- | :--- | :--- | :--- | :--- |
| **Node.js** | `24.22.1` | `24.24.0` (`node:24-slim`) | `24.22.1` | `.nvmrc` |
| **pnpm** | `10.19.0` | `10.19.0` | `10.19.0` | `package.json` (`packageManager`) |
| **Python** | `3.13.15` | `3.13.11` (`uv:python3.13-bookworm-slim`) | `3.13.15` | `.python-version` |
| **uv** | `0.12.4` | `0.9.30` | `0.12.4` | `setup-uv` (`version: 0.12.4`) |
| **Turborepo** | `2.11.14` (`--concurrency=2`) | `2.11.14` | `2.11.14` (`--concurrency=2`) | `package.json` + `pnpm-lock.yaml` |
| **Ruff / mypy / Pytest** | `0.17.6` / `2.4.1` / `9.2.0` | `0.17.6` / `2.4.1` / `9.2.0` | Locked in `uv.lock` | `pyproject.toml` + `uv.lock` |
| **ESLint / Prettier / Vitest** | `9.39.5` / `3.10.2` / `5.1.2` | `9.39.5` / `3.10.2` / `5.1.2` | Locked in `pnpm-lock.yaml` | `pnpm-lock.yaml` |

## Preserved Exceptions
- **No Unnecessary Dependency Upgrades:** Keep `setuptools 84.2.1`, `eslint 9.39.5`, and `StarletteDeprecationWarning` (`httpx` / `starlette.testclient`) intact until dedicated dependency-upgrade specs.
- **Cross-Runtime Test Scope:** Python-only Linux containers run `13` Pytest tests; CI `contracts-parity` installs both `Node 24.22.1` and `Python 3.13.15` to run all `14` Pytest tests without silent skips.
