# SPEC-002 Phase A: Defensive Application Assurance Evaluation (Domain J)

- **Approved Defensive Capabilities Only:**
  - **Static Code & Config Checks (`MOD-06`, `MOD-07`):** Ruff, mypy, Semgrep-compatible defensive rules, complexity/file-size (`≤ 999` lines) checks, and external SARIF 2.1.0 import (treated as untrusted input).
  - **Dependency, SBOM & Supply Chain (`MOD-06`):** `pip-audit` (`Apache-2.0`), OSV/lockfile vulnerability checks, OSS license policy (`LICENSE_REGISTER.md`), and OpenSSF Scorecard (`Apache-2.0`) JSON ingestion.
  - **Secret Detection (`MOD-06`):** Pattern/entropy scanning with immediate masking (`BR-008`); plaintext secrets are never persisted or exported.
  - **Functional QA, Accessibility & Performance (`MOD-08`–`10`, `22`–`23`):** Isolated sandboxed Playwright (`Apache-2.0`), `axe-core` (`MPL-2.0`, unmodified), and Lighthouse (`Apache-2.0`) executed **only** against explicitly attested staging/preview URLs passing SSRF egress blocks (`169.254.169.254`, RFC1918, loopback).
  - **Promise-to-Product & Safe Fix Sandbox (`MOD-11`–`16`):** Untrusted PRD extraction (`Draft`), missing/stubbed feature detection, unified deduplicated findings, isolated patch staging, mandatory `MOD-16` independent retesting, and human approval before PR draft export (`BR-017`).
- **Explicit Prohibitions:** Zero autonomous exploitation, zero offensive payload generation, zero unrestricted live-target scanning, and zero claims of absolute security or legal compliance (`BR-019`, `BR-022`, `BR-028`).
