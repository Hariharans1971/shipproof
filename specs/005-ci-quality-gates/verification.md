# SPEC-005: Verification Evidence (Phases A–G.2)

**Branch:** `chore/005-ci-quality-gates`
**Base Commit:** `0acd6e4` (`SPEC-004` merged via PR #8; tree matches `a212d3d`)
**Hosted Runs:**
- `0c4c5e4` → Run [`48593440040`](https://github.com/Hariharans1971/shipproof/actions/runs/48593440040) (**Failed** at `governance` due to `pnpm` dependency in `test_06`; `contracts-parity` skipped; `ci-gate` failed as designed)
- `c360a34` → Run [`48597886006`](https://github.com/Hariharans1971/shipproof/actions/runs/48597886006) (**Passed**: `governance`, `quality-and-tests`, `contracts-parity`, `infra-smoke`, `security`, `windows-compat`, and `ci-gate` succeeded; `release-source-gate` skipped as expected for `develop` PR)
**Status:** `Phase G.2 Scanner Integrity Hardening Ready` (Pending final hosted re-run after Phase G.2 push)

---

## 1. Phase G.1 Hosted Failure & Recovery (`0c4c5e4` → `c360a34`)

- **Root Cause:** `governance` job runs Python/`uv` only, while `scripts/test_spec_005_validators.py` invoked `pnpm` in `test_06` (`FileNotFoundError`).
- **Remediation:** Split `scripts/test_spec_005_validators.py` into `--mode governance` (hermetic pure-Python suites) and `--mode full` (including `ruff`/`mypy`/`pytest`/`lint-imports`/`uv lock --check`/`pnpm` Zod mismatch), verified by hosted run `48597886006`.

---

## 2. Phase G.2 Scanner Integrity Findings & Remediation

- **Finding:** `.github/workflows/ci.yml` `security` job previously downloaded `actionlint` (`v1.7.12`), `gitleaks` (`v8.30.1`), and `osv-scanner` (`v2.7.1`) via `curl` without SHA-256 verification before extraction/execution.
- **Remediation:**
  - Added [`scripts/scanner-integrity-manifest.json`](../../scripts/scanner-integrity-manifest.json) pinning exact upstream asset names, versions, licenses, release URLs, checksum manifest URLs, and SHA-256 digests.
  - Added [`scripts/install_verified_scanner.py`](../../scripts/install_verified_scanner.py) failing closed on missing/invalid checksums, SHA-256 mismatches, failed downloads, unsafe tar members, or unsupported platforms before extraction/execution.
  - Updated [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) `security` job to install all three scanners via `install_verified_scanner.py --check-host-platform`.
  - Updated [`scripts/verify_spec_005.py`](../../scripts/verify_spec_005.py) to disallow direct `curl`/`wget` binary downloads in `ci.yml` and validate `scanner-integrity-manifest.json`.
  - Added `test_10_scanner_integrity_verification_fixtures` in [`scripts/test_spec_005_validators.py`](../../scripts/test_spec_005_validators.py).
- **Verified Upstream Sources:**
  - `rhysd/actionlint` `v1.7.12` (`MIT`): `actionlint_1.7.12_linux_amd64.tar.gz` (`sha256:8aca8db96f1b94770f1b0d72b6dddcb1ebb8123cb3712530b08cc387b349a3d8` via `actionlint_1.7.12_checksums.txt`)
  - `gitleaks/gitleaks` `v8.30.1` (`MIT`): `gitleaks_8.30.1_linux_x64.tar.gz` (`sha256:551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb` via `gitleaks_8.30.1_checksums.txt`)
  - `google/osv-scanner` `v2.7.1` (`Apache-2.0`): `osv-scanner_linux_amd64` (`sha256:fb7dab19a8bd9bbe5c3189f09d4b7ee1820c9553a23bac202648a56efd2f6ee8` via `osv-scanner_SHA256SUMS` + `multiple.intoto.jsonl`)
  - `aquasecurity/trivy-action` `v0.36.0` (`a9c7b0f06e461e9d4b4d1711f154ee024b8d7ab8`): pinned by 40-char commit SHA; transitively delegates Trivy binary/DB download to `aquasecurity/setup-trivy` over HTTPS.

---

## 3. Phase G.2 Local Verification Matrix

| Check | Exact Command | Status |
| :--- | :--- | :--- |
| Governance & spec validators | `verify_governance.py`, `verify_spec_001..005.py`, `verify_repo_completeness.py` | **Passed** |
| Controlled fixture suites | `test_validators.py` (`3/3`), `test_spec_002` (`28/28`), `003` (`18/18`), `004` (`3/3`), `test_repo_completeness.py` (`17/17`) | **Passed** |
| `SPEC-005` governance & full suites | `test_spec_005_validators.py --mode governance` (`8/8`, incl. checksum fixtures) & `--mode full` (`10/10`) | **Passed** |
| Monorepo quality gates | `pnpm exec turbo run lint typecheck test build --force --concurrency=2` & `format:check` | **Passed** (`24/24` Turbo tasks, Prettier clean) |
| Python lock, boundaries & tests | `uv lock --check`, `uv run --locked lint-imports`, `uv run --locked pytest` | **Passed** (`2/2` contracts, `14/14` Pytest) |
| Dependency audits | `uv run --locked pip-audit` & `pnpm audit --audit-level=high` | **Passed** |
| Spec Kit & whitespace | `specify integration status` & `git diff --check` | **Passed** |
| Docker Compose smoke | `docker compose config --quiet` / `verify_infra_smoke.py` | **Deferred/Skipped Locally** if Docker daemon stopped (covered in hosted `infra-smoke`) |

---

## 4. Acceptance Criteria & Remaining Limitations

- **`SPEC-005-AC-001`–`AC-008`, `AC-010`–`AC-012`:** Verified locally and in hosted run `48597886006` (Phase G.2 hosted re-run pending push).
- **`SPEC-005-AC-009` (`release-source-gate`):** Verified via controlled Git fixture tests (`test_05`); **not yet hosted-verified** because `release-source-gate` only executes on PRs targeting `main`.
