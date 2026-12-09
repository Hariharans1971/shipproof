# Contributing to ShipProof

Thank you for contributing to ShipProof. All human engineers and AI coding agents must follow [`.specify/memory/constitution.md`](./.specify/memory/constitution.md) and [`AGENTS.md`](./AGENTS.md).

---

## 1. Specification-Driven Workflow

- Work follows `Research → Specify → Clarify → Plan → Tasks → Analyze → Approve → Implement → Verify → Review → Merge → Release`.
- See [SPECIFICATION_WORKFLOW.md](./docs/governance/SPECIFICATION_WORKFLOW.md) and [SPECIFICATION_REGISTER.md](./docs/releases/SPECIFICATION_REGISTER.md).

## 2. Git & PR Standards

- **Protected Branches:** `main` and `develop`. One branch per `SPEC-XXX` created only when work begins.
- **Commits:** Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, `test:`, `refactor:`).
- **PRs:** Must complete [`.github/PULL_REQUEST_TEMPLATE.md`](./.github/PULL_REQUEST_TEMPLATE.md) and pass all [QUALITY_GATES.md](./docs/governance/QUALITY_GATES.md) checks.

## 3. Code & Security Standards

- **File Size:** Maximum **999 lines** per manually maintained source file (target 100–400 lines).
- **Security & Privacy:** Never commit secrets; never bypass tenant isolation or server-side RBAC; defensive assurance only. See [SECURITY.md](./SECURITY.md).
