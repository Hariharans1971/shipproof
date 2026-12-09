---
name: code-review
description: Review PRs and code changes for correctness, modularity, file-size compliance, security, and test coverage.
---

# Code Review Skill

## Checklist
1. Verify no manual source file reaches 1,000 lines (target 100–400 lines).
2. Check for duplicated logic, circular imports, or missing error handling.
3. Verify RBAC (`policies.py`), tenant scoping, and untrusted input validation.
4. Confirm all required tests (`pytest`, `vitest`, isolation tests) and quality gates (`ruff`, `mypy`, `tsc`) pass.
