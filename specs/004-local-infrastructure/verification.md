# SPEC-004: Verification Evidence

**Branch:** `chore/004-local-infrastructure`
**Base Commit:** `4886b31` (`SPEC-003` merged via PR #7)
**Status:** Verified (`7/7` tasks, `7/7` ACs; Pending Phase G Approval)

---

## Verification Matrix

| Check | Command | Result |
| :--- | :--- | :--- |
| Compose config | `docker compose config --quiet` | **Passed** (`exit=0`) |
| Containers healthy | `docker compose up -d --wait` & `docker compose ps` | **Passed** (`postgres`, `valkey`, `seaweedfs` all `healthy`) |
| Infra smoke (PG, Valkey, S3) | `python scripts/verify_infra_smoke.py` | **Passed** (`exit=0`, loopback ports, auth, anonymous denial, restart persistence) |
| Linux Node/JS clean-install | `docker run --rm -v "${PWD}:/src:ro" node:24-slim ...` | **Passed** (`exit=0`, `Node v24.24.0`, `pnpm 10.19.0`, `@esbuild/linux-x64@0.28.2`, `14` Vitest, `next build`) |
| Linux Python/`uv` clean-install | `docker run --rm -v "${PWD}:/src:ro" ghcr.io/astral-sh/uv:python3.13-bookworm-slim ...` | **Passed** (`exit=0`, `Python 3.13.11`, `uv 0.9.30`, `ruff`, `mypy`, `lint-imports`, `13` Pytest, `/api/v1/health` `200`) |
| SPEC-003 app regression | `pnpm exec turbo run lint typecheck test build --force` & `pnpm run format:check` & `uv sync --locked --check` & `uv run --locked lint-imports` & `uv run --locked pytest` | **Passed** (`24/24` Turbo tasks, `14/14` Pytest, `2/2` import-linter contracts) |
| Governance, specs & completeness | `verify_governance.py`, `verify_spec_001..004.py`, `verify_repo_completeness.py`, fixture suites, `git diff --check` | **Passed** (`exit=0`) |

---

## Container Images & Resolved Digests

`compose.yaml` uses **pinned version tags** (not `@sha256:...` digest pins in the Compose file); the exact resolved digests observed during `SPEC-004` verification are recorded below:

- `postgres:17-alpine` — `sha256:cc4e2396139bef278ab10859a6c70354cdf388d845381a01ca0aadce12f104c0` (`127.0.0.1:15432->5432/tcp`)
- `valkey/valkey:8-alpine` — `sha256:bed06242130285d540e3ab29a3a4128b72a05aeef0753d89320d5c1bd9a3998f` (`127.0.0.1:6379->6379/tcp`)
- `chrislusf/seaweedfs:4.57` — `sha256:ac75168c58bd25cb9a01ae7e41647373c53a20894ed5696f3aa2d17f12a29e6f` (`127.0.0.1:8333->8333/tcp`)
- `node:24-slim` — `sha256:115c0283a4266dd3efe6c0cd3841738842d8fd66fb8b4fd2eebbaee2ff7d27b8`
- `ghcr.io/astral-sh/uv:python3.13-bookworm-slim` — `sha256:531f855bda2c73cd6ef67d56b733b357cea384185b3022bd09f05e002cd144ca`

---

## Known Limitations & Toolchain Differences

- **Windows vs. Linux Toolchain Versions (No Exact Parity Claimed):**
  - **Windows Host:** `Python 3.13.15`, `Node v24.22.1`, `pnpm 10.19.0`, `Docker Desktop 4.102.0`, `Docker Engine 29.10.1`, `Docker Compose 5.8.1`.
  - **Linux Containers (`5.15.146.1-microsoft-standard-WSL2`):** `node:24-slim` (`Node v24.24.0`, `pnpm 10.19.0`); `ghcr.io/astral-sh/uv:python3.13-bookworm-slim` (`Python 3.13.11`, `uv 0.9.30`).
- **Cross-Runtime Test Scope:** Python-only Linux container ran `13` Pytest tests (excluding `tests/test_openapi_zod_parity.py`, which requires `pnpm` on `PATH`), while Windows ran all `14` Pytest tests. Complete cross-language Linux CI verification and runtime consistency are assigned to `SPEC-005` (`CI & Quality Gates`).
- **Preserved Upstream Warnings & Scope:** Upstream `StarletteDeprecationWarning` (`httpx` / `starlette.testclient`) and Python/ESLint compatibility exceptions are preserved; `SPEC-004` establishes local development infrastructure only and does not claim production readiness.
- **CodeRabbit Status:** No `.coderabbit.yaml` or GitHub CodeRabbit workflow exists in `.github/`; user-level Antigravity CodeRabbit plugin is installed, `coderabbit` CLI is not installed, and zero local diffs were transmitted externally.

---

## Concise Lessons Recorded

1. Host port `5432` was occupied by Windows service `postgresql-x64-18` (PID `9396`); defaulting `POSTGRES_PORT=15432` while keeping container port `5432` resolves the conflict cleanly.
2. `mypy` in `apps/api` and `apps/worker` must be invoked per package directory (`--config-file pyproject.toml src`) rather than passing both `src` roots together, avoiding `Duplicate module named "src"`.
3. `tests/test_openapi_zod_parity.py` requires both `uv` and `pnpm` in `PATH`, so Python-only Linux containers skip that cross-runtime test while Windows/full CI runs all `14` Pytest tests.
