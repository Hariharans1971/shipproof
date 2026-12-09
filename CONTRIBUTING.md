# Contributing to ShipProof

Thank you for contributing to ShipProof. All human engineers and AI coding agents must follow the standards below and the canonical rules in [AGENTS.md](./AGENTS.md).

---

## 1. Git Workflow

- **Protected Branches:** `main` (releases only) and `develop` (integration). Never commit directly to `main` or `develop`.
- **Working Branches:** Create branches only when work begins: `feat/*`, `fix/*`, `refactor/*`, `docs/*`, `test/*`, `chore/*`, `release/*`, `hotfix/*`.
- **Commits:** Use [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `chore:`, `test:`, `refactor:`).

---

## 2. Code & File-Size Standards

- **1,000-Line Hard Ceiling:** No manually maintained source file may reach 1,000 lines (target 100–400 lines).
- **Domain Separation:** Separate routing, schemas, models, repositories, services, authorization policies, and tests.
- **Quality Gates:** All PRs must pass `ruff`, `mypy`, `pytest` (including cross-tenant isolation tests), `pnpm lint`, `pnpm typecheck`, `vitest`, and `pip-audit`. See [QUALITY_GATES.md](./docs/testing/QUALITY_GATES.md).

---

## 3. Security & Privacy

- Never commit secrets, credentials, or customer data.
- Never bypass tenant isolation or server-side RBAC.
- Review [SECURITY.md](./SECURITY.md) and [SECURITY_REQUIREMENTS.md](./docs/security/SECURITY_REQUIREMENTS.md) before submitting changes.
