# SPEC-005: Quickstart & Local CI Dry-Run

## 1. Local Pre-PR Verification Commands (PowerShell 5.1)
Run these commands locally before pushing (bounded Turbo concurrency prevents `exit 134` memory pressure):
```powershell
python scripts/verify_governance.py
python scripts/verify_spec_005.py
python scripts/verify_repo_completeness.py --mode working
pnpm exec turbo run lint typecheck test build --force --concurrency=2
pnpm run format:check
uv lock --check
uv run --locked lint-imports
uv run --locked pytest
```

## 2. Product Owner GitHub Configuration Checklist (Manual)
1. Confirm GitHub repository visibility (`Public` vs. `Private`) and plan (`Free` vs. `Team`/`Enterprise`).
2. Enable **Dependabot alerts** and **Dependabot security updates** in Repository Settings > Code security.
3. After the first green `CI` workflow run on `develop` / PR, verify exact check names in the PR Checks tab, then add them to `shipproof-develop-protection` and `shipproof-main-protection` per [`branch-protection-plan.md`](./branch-protection-plan.md).
4. Keep CodeRabbit Autofix disabled; trigger manual PR reviews with `@coderabbitai review` when desired.
