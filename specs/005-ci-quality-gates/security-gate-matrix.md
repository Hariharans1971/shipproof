# SPEC-005: Security-Gate Matrix

| Security Domain | Selected Tool | Severity Threshold | Exception & Expiry Policy | Plan / Privacy Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Secret Detection** | `gitleaks` CLI (`v8.30.1`, `MIT`) | Block on any confirmed secret finding | Allowlist only via `.gitleaks.toml` with justification & review date | Runs locally on runner; no external upload |
| **Workflow Linting** | `rhysd/actionlint` (`v1.7.12`, `MIT`) | Block on any workflow/shellcheck error | None | Static YAML/shell validation |
| **Python Dep CVEs** | `pip-audit` (`v2.10.1`, `Apache-2.0`) | Block on `High` / `Critical` unmitigated CVE | Time-bound `--ignore-vuln` with PO approval & `<= 30`-day expiry | Uses `uv.lock` |
| **JS/TS Dep CVEs** | `pnpm audit --audit-level=high` | Block on `High` / `Critical` unmitigated CVE | Time-bound `pnpm.auditConfig.ignoreCves` with PO approval & `<= 30`-day expiry | Uses `pnpm-lock.yaml` |
| **Unified Lockfile & License** | `google/osv-scanner` (`v2.7.1`, `Apache-2.0`) | Block on `High`/`Critical` CVE or `AGPL`/`SSPL`/`GPL` | Explicit PO exception register | Scans both `uv.lock` & `pnpm-lock.yaml` |
| **Container & Config** | `aquasecurity/trivy` (`v0.77.0`, `Apache-2.0`) | Block on `CRITICAL` OS/config findings (`HIGH` reported) | Documented upstream-image exception with expiry | Scans `compose.yaml` & pinned images |
| **SAST (CodeQL)** | `github/codeql-action` (`v4.39.6`) | Deferred / Optional | Requires Public repo or GitHub Team/Enterprise + GHAS | **Do not block Free private repos** |
| **AI PR Review** | CodeRabbit | Non-blocking / Manual (`@coderabbitai review`) | Autofix disabled (`auto_review: false`) | Low-star/private Free-tier limits apply |

---

## Supply-Chain Integrity & Transitive Trust Assumptions

- **Direct Scanner Binaries (`actionlint`, `gitleaks`, `osv-scanner`):** Pinned in [`scripts/scanner-integrity-manifest.json`](../../scripts/scanner-integrity-manifest.json) with official upstream SHA-256 digests and installed via [`scripts/install_verified_scanner.py`](../../scripts/install_verified_scanner.py) (fail-closed on missing/mismatched SHA-256, failed download, unsafe tar member, or unsupported platform).
- **Third-Party Actions:** All `uses:` references in [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) are pinned to 40-character commit SHAs (`actions/checkout`, `pnpm/action-setup`, `actions/setup-node`, `astral-sh/setup-uv`, `aquasecurity/trivy-action`).
- **Transitive Runtime Downloads:** `aquasecurity/trivy-action` (`v0.36.0`) transitively invokes `aquasecurity/setup-trivy` to download the Trivy binary and vulnerability/config databases over HTTPS; `astral-sh/setup-uv` and `actions/setup-node` fetch pinned toolchain archives over HTTPS.
