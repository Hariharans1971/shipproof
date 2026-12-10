# SPEC-005: Research & Reference Repository Evaluation

**Date:** 2026-12-10
**Scope:** Phases A & A.1 upstream documentation, licensing, plan constraints, and reference repository patterns.

---

## 1. Upstream Reference Commits, Tags & Licenses

| Repository / Tool | Reviewed Tag / Version | Full Commit SHA | License | Adoption Decision |
| :--- | :--- | :--- | :--- | :--- |
| `actions/checkout` | `v7.0.1` | `3d3c42e5aac5ba805825da76410c181273ba90b1` | `MIT` | **Adopted** (pin to full SHA) |
| `actions/setup-node` | `v7.2.0` | `8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce` | `MIT` | **Adopted** (`node-version-file: .nvmrc`, `cache: pnpm`) |
| `astral-sh/setup-uv` | `v10.4.2` | `36300bab3f61b84e19f32b6bd26b7897f3c7e951` | `MIT`/`Apache-2.0` | **Adopted** (`version: 0.12.4`, `python-version: 3.13.15`, `enable-cache: true`) |
| `pnpm/action-setup` | `v6.1.1` | `9bbca1e9dc2902adb87e8780fe5c98796985a62d` | `MIT` | **Adopted** (reads `packageManager` from `package.json`) |
| `rhysd/actionlint` | `v1.7.12` | `914e7df21a07ef503a81201c76d2b11c789d3fca` | `MIT` | **Adopted** (workflow YAML + shellcheck/pyflakes static lint) |
| `gitleaks/gitleaks` | `v8.30.1` | `83d9cd684c87d95d656c1458ef04895a7f1cbd8e` | `MIT` | **Adopted (CLI)** (avoids `gitleaks-action` `v3.0.0` org license key) |
| `google/osv-scanner` | `v2.7.1` | `7f97ec2cfa6a4aab0e042fa67e40958774d1ab8b` | `Apache-2.0` | **Adopted** (unified lockfile CVE + license check for `pnpm-lock.yaml` & `uv.lock`) |
| `pypa/pip-audit` | `v2.10.1` | `8894eb8cee033531a1fbd9f2fb160892531c14e3` | `Apache-2.0` | **Adopted** (already in `pyproject.toml` dev deps) |
| `aquasecurity/trivy` | `v0.77.0` (`trivy-action` `v0.36.0`) | `a9c7b0f06e461e9d4b4d1711f154ee024b8d7ab8` | `Apache-2.0` | **Adopted** (container image & `compose.yaml` misconfig scan) |
| `github/codeql-action` | `v4.39.6` | `ffc7fcb0bf2af26a8781c331b5da2f3c9cbe7a2e` | `MIT` | **Conditional / Deferred** (unavailable on private repos on GitHub Free/Pro without GHAS) |
| `vercel/turborepo` | `v2.11.14` | `981e4291524fc18715888d03ed7f7ae58cf16c18` | `MPL-2.0` | **Adopted** (existing monorepo runner; `--concurrency=2`) |
| `fastapi/full-stack-fastapi-template` | `0.12.0` | `84c5a9e11a9e58262599e3d772f5386924e02ca7` | `MIT` | **Pattern Reference** (Docker Compose CI smoke + Playwright/pytest CI layout) |
| `coderabbitai/skills` | `v1.2.2` | `218590c03ecb1eee32e203bcad40b1acf98346de` | `MIT` | **Manual / Non-Blocking** (user-level plugin; `@coderabbitai review`; no Autofix) |
| `open-gsd/gsd-core` & `snarktank/ralph` | `v1.24.0` / `6c53cb0` | `bc63f54` / `6c53cb0` | `MIT` | **Patterns Retained Only** (captured in `BOUNDED_ITERATION_WORKFLOW.md`) |

---

## 2. Rejected / Deferred Tools & Plan Constraints

1. **Docker Scout:** Rejected for MVP CI in favor of `trivy` (`Apache-2.0`), avoiding Docker Hub login/rate-limit coupling and duplicate container scanners.
2. **GitHub CodeQL (`codeql-action`):** Per official GitHub docs, CodeQL code scanning is free for **public** repositories but **blocked on private repositories** under GitHub Free/Pro without GitHub Team/Enterprise + GitHub Code Security (GHAS). Deferred as optional/conditional until repository visibility/plan is confirmed.
3. **GitHub Dependabot:** Available free on **both public and private** repositories; recommended for Product Owner enablement (`.github/dependabot.yml` in Phase D).
4. **GitHub Branch Protection & Rulesets:** Available on **public** repos (Free) and **private** repos (Pro/Team/Enterprise). Owner previously reported `shipproof-main-protection` and `shipproof-develop-protection` active; exact enforcement must be verified in GitHub UI.
5. **CodeRabbit:** Public repos with low star counts may require manual triggers (`@coderabbitai review`), and private Free-tier repos receive summaries only. Never block CI on CodeRabbit.
6. **Gitleaks Action vs. CLI:** `gitleaks/gitleaks-action` (`v3.0.0`) requires `GITLEAKS_LICENSE` for organization repos; running `gitleaks` CLI (`v8.30.1`, `MIT`) directly avoids license-key friction while keeping secret scanning deterministic.
