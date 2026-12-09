# ShipProof — AI Coding Agent Governance

**Canonical Entry Point:** [`AGENTS.md`](../../AGENTS.md)  
**Canonical Constitution:** [`.specify/memory/constitution.md`](../../.specify/memory/constitution.md)  
**Last Updated:** 2026-12-09

---

## 1. Mandatory 12-Step Agent Execution Protocol

Every AI coding agent (Antigravity, Kilo Code, OpenCode, GitHub Copilot, or CLI/IDE assistant) MUST:
1. Inspect the current Git branch and working tree status.
2. Read [`.specify/memory/constitution.md`](../../.specify/memory/constitution.md).
3. Read [`AGENTS.md`](../../AGENTS.md).
4. Read the active specification (`specs/<NNN>-<slug>/spec.md`).
5. Read applicable ADRs (`docs/adr/`).
6. Load relevant skills from `.agents/skills/*/SKILL.md`.
7. Review completed and pending tasks (`tasks.md`).
8. Work strictly within approved specification scope.
9. Verify all changes with actual commands/tests.
10. Update `PROJECT_STATUS.md` and `tasks.md` accurately.
11. Report blockers and actual test results (including skipped/failed checks).
12. Stop before unauthorized operations (code outside scope, commits, pushes, merges, deployments).

---

## 2. Tool-Specific Adapter Matrix

| Agent / Tool | Native Config Path | Integration Strategy |
| :--- | :--- | :--- |
| **Antigravity (Primary IDE)** | `.agents/rules/shipproof-core.md` + `.agents/skills/` | `always_on` rule bridging to `AGENTS.md` + constitution; 20 custom skills + 9 official Spec Kit `agy` skills (`speckit-*`). |
| **Universal / OpenCode** | `AGENTS.md` | Natively reads root `AGENTS.md`. |
| **GitHub Copilot** | `.github/copilot-instructions.md` | Repo-wide Markdown bridge pointing to `AGENTS.md` + constitution. |
| **Kilo Code** | `kilo.jsonc` + `.kilo/rules/shipproof-core.md` | `kilo.jsonc` loads `AGENTS.md` + `.kilo/rules/shipproof-core.md`. |

All tool-specific adapters MUST reference `AGENTS.md` and `.specify/memory/constitution.md` rather than duplicating or contradicting policies.

---

## 3. Switching Coding Agents Safely

Do not maintain multiple conflicting active Spec Kit integrations. To switch the active Spec Kit integration (e.g., from `agy` to another supported agent):
1. Verify a clean working tree (`git status`) and back up or review any customized files.
2. Test `specify integration switch <target> --script py` in a temporary directory first.
3. Run `specify integration switch <target> --script py` in the repository without `--force`.
4. Confirm `.specify/memory/constitution.md`, `AGENTS.md`, `specs/`, `docs/`, and the 20 custom `.agents/skills/` remain intact, and re-run `python scripts/verify_governance.py`.
