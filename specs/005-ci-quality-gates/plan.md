# SPEC-005: Implementation Plan & CI Architecture

**Branch:** `chore/005-ci-quality-gates`
**Target:** Modular GitHub Actions CI/CD + Quality/Security Gates (`v0.1.0` toward `v0.3.0` MVP)

---

## 1. CI Pipeline Architecture (`.github/workflows/ci.yml`)

```mermaid
flowchart LR
  Trigger["PR (develop/main) / Push / Dispatch"] --> Gov["governance (Ubuntu)"]
  Trigger --> LintFmt["quality-and-tests (Ubuntu)"]
  Trigger --> Sec["security (Ubuntu)"]
  Trigger --> Win["windows-compat (Windows)"]
  Gov --> Contracts["contracts-parity (Ubuntu: Node + Python)"]
  LintFmt --> Contracts
  LintFmt --> Infra["infra-smoke (Ubuntu: Docker Compose)"]
  Gov --> Gate["ci-gate (Required Summary Check)"]
  LintFmt --> Gate
  Sec --> Gate
  Contracts --> Gate
  Infra --> Gate
  Win --> Gate
  Trigger --> RelGate["release-source-gate (PR -> main only)"]
```

### Job Design & Exact Required-Check Names
1. **`governance` (`ubuntu-latest`, 10m):** `verify_governance.py`, `verify_spec_001..005.py`, all validator fixture suites, `verify_repo_completeness.py --mode committed --ref HEAD`, `specify integration status`, `git diff --check`.
2. **`quality-and-tests` (`ubuntu-latest`, 15m):** `pnpm install --frozen-lockfile --strict-peer-dependencies`, `uv sync --locked --all-packages`, `pnpm exec turbo run lint typecheck test build --force --concurrency=2`, `pnpm run format:check`, `uv run --locked ruff format --check`, `uv run --locked lint-imports`, FastAPI `/api/v1/health` smoke.
3. **`contracts-parity` (`ubuntu-latest`, 10m, needs `governance`, `quality-and-tests`):** Both `Node 24.22.1` + `Python 3.13.15` installed; runs `uv run --locked pytest tests/test_openapi_zod_parity.py tests/test_python_isolation.py` (fails if `pnpm` missing; zero silent skips).
4. **`infra-smoke` (`ubuntu-latest`, 15m, needs `quality-and-tests`):** `docker compose config --quiet`, `docker compose up -d --wait`, `python scripts/verify_infra_smoke.py`, `always()` teardown `docker compose down -v`.
5. **`security` (`ubuntu-latest`, 15m):** `actionlint`, `gitleaks` CLI, `pnpm audit --audit-level=high`, `uv run --locked pip-audit`, `osv-scanner` (`pnpm-lock.yaml` + `uv.lock`), `trivy` (`compose.yaml` + container images).
6. **`windows-compat` (`windows-latest`, 15m):** Minimal parity check (`uv sync --locked --all-packages`, `pnpm install --frozen-lockfile`, `uv run --locked pytest`, `pnpm --filter @shipproof/contracts test`).
7. **`release-source-gate` (`ubuntu-latest`, 5m, `if: github.base_ref == 'main'`):** Validates source branch is `release/*` or `hotfix/*` and logs `INC-001` ancestry/tree diff check.
8. **`ci-gate` (`ubuntu-latest`, 5m, `if: always()`):** Single stable aggregate gate verifying all required upstream jobs succeeded (excluding skipped `release-source-gate` on `develop` PRs).

---

## 2. Docker & Resource Decisions

- **Resource-Bounded Turbo:** Always invoke `turbo run ... --concurrency=2` in CI and local Windows to stay safely within ~3.7 GiB Docker/WSL2 memory budgets (`exit 134` heap failure observed previously at unbounded concurrency).
- **Digest Pinning Evaluation:** `compose.yaml` keeps readable version tags (`postgres:17-alpine`, `valkey/valkey:8-alpine`, `chrislusf/seaweedfs:4.57`) with exact resolved `amd64`/multi-arch digests documented in `SPEC-004` `verification.md`, or optional `@sha256:...` pinning approved in Phase D (`SPEC-005-DEC-004`).

---

## 3. Phase Execution Plan (Post-Phase C Approval)

1. **Phase D:** Product Owner approves `SPEC-005` decisions (`DEC-001`–`DEC-008`).
2. **Phase E:** Implement `.github/workflows/ci.yml`, `.github/dependabot.yml`, optional `.coderabbit.yaml` (manual-only, Autofix disabled), and negative CI fixture tests.
3. **Phase F:** Run local dry-run verification, `actionlint`, validator suites, and verify actual GitHub Actions run names on PR before updating rulesets.
4. **Phase G:** Explicit staging, commit, push, PR review, and Product Owner ruleset checklist execution.
