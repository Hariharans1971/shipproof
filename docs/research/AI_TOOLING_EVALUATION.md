# ShipProof — AI Development Tooling Evaluation Summary

**Date:** 2026-12-10
**Scope:** Engineering process tooling evaluation on `chore/004-local-infrastructure` targeting `v0.3.0` MVP
**Governing Standards:** [`AGENTS.md`](../../AGENTS.md) · [`.specify/memory/constitution.md`](../../.specify/memory/constitution.md) · [`BOUNDED_ITERATION_WORKFLOW.md`](../governance/BOUNDED_ITERATION_WORKFLOW.md)

---

## 1. Decision Matrix

| Tool / Repository | Exact Reference | License | Decision | Rationale |
| :--- | :--- | :--- | :--- | :--- |
| **`open-gsd/gsd-core`** | `bc63f5476676e6dcc47cb258aa0ed448715badcc` (`v1.24.0`) | `MIT` | **Reject full install; retain ideas** | Isolated sandbox evaluation confirmed no overwrites to `AGENTS.md` or `.specify/`, but it adds 72 `gsd-*` skills, POSIX-shell hooks, `.agents/mcp_config.json`, global defaults, and a competing `.planning/` workflow. |
| **`gsd-build/get-shit-done`** | `bdcaab2c752d9a33a1a1ca9acf3a3c81fb991815` (`v1.0.11`) | `MIT` | **Reject (Archived)** | Superseded upstream by `open-gsd/gsd-core`. |
| **`snarktank/ralph`** | `6c53cb0b831ebe8739c6a003e22af14902d8b0b5` | `MIT` | **Reject `ralph.sh`; adopt bounded workflow** | `ralph.sh` targets Amp/Claude Code with `--dangerously-allow-all` / `--dangerously-skip-permissions`, auto-commits, and `prd.json`. Replaced by [`BOUNDED_ITERATION_WORKFLOW.md`](../governance/BOUNDED_ITERATION_WORKFLOW.md). |
| **`coderabbitai/skills`** | `218590c03ecb1eee32e203bcad40b1acf98346de` (`v1.2.2`) | `MIT` | **Optional user-level review-only** | Native Antigravity Marketplace plugin (`coderabbit`) installed at user level; standalone CLI (`coderabbit auth login`) is separate from MCP OAuth. Review-only (`--agent --uncommitted`), no auto-fix, and no external diff transmission without explicit approval. |
| **`jlcodes99/vscode-antigravity-cockpit`** | `14d40df3771d399a0596221351852bcc721b423a` (`2.1.53`) | `MIT` (non-commercial disclaimer) | **Exclude from repo** | README disclaimer restricts usage to personal learning/research and prohibits commercial use; multi-account switching and wake-up features are prohibited. |
| **`RooCodeInc/Roo-Code`** | `b867ec9145750d0ae1ff7f02d35406e9bf2a0b16` (`cli-v0.0.48`) | `Apache-2.0` | **Reject (Archived)** | Discontinued and archived (`2026-05-15`); no replacement coding agent needed. |
| **`microsoft/playwright-mcp`** | `954f81afe2c4cf9caa5da46a65a307831d7554fa` (`0.0.86`) | `Apache-2.0` | **Defer until `SPEC-013`/`SPEC-029`** | Antigravity already provides a built-in `browser` subagent; `@playwright/mcp` may be evaluated later for authorized local/staging UI verification. |

---

## 2. Retained Engineering Practices

1. **Spec Kit Remains Authoritative:** All 70 specifications (`SPEC-000`–`SPEC-069`), `.specify/`, `AGENTS.md`, and `specs/<NNN>-<slug>/tasks.md` remain the single source of truth.
2. **Bounded Task Iteration ([`BOUNDED_ITERATION_WORKFLOW.md`](../governance/BOUNDED_ITERATION_WORKFLOW.md)):**
   - Single approved task at a time, maximum 3 implementation attempts, fresh-context subagent execution when supported, actual test evidence before marking `[x]`, concise lessons in `verification.md`, and hard prohibitions on automatic commits, pushes, merges, deployments, or policy changes.
3. **Clean Global Environment:** Verified that isolated GSD Core evaluation left no global `~/.gsd` configuration, hooks, or MCP entries.
4. **Sufficient Local Toolchain:** Python 3.13, `ruff`, `mypy`, `pytest`, `import-linter`, `pip-audit`, ESLint, Prettier, Docker, and official IDE extensions are already present without broad extension packs.
