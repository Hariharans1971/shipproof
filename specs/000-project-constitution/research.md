# SPEC-000: Research Findings

**Research Date:** 2026-12-09  
**Sources:** `https://github.com/github/spec-kit` (`v1.4.9`, commit `37ab63b4bd3040d66dbdabfe212007500bf34b9d`), `https://github.com/Fission-AI/OpenSpec`, `https://agents.md`, `https://docs.github.com/en/copilot`, `https://kilo.ai/docs`, `https://opencode.ai/docs`, `https://antigravity.google`, `https://csrc.nist.gov/pubs/sp/800/218/final`, `https://owasp.org/www-project-application-security-verification-standard/`.

## Key Findings

1. **Specification Framework:** `github/spec-kit` (`v1.4.9`, MIT) selected over `Fission-AI/OpenSpec` (MIT) and manual Markdown SDD due to native `.specify/memory/constitution.md` support, Python 3.13 + `uv 0.12.4` readiness, and `--script py` cross-platform support.
2. **PowerShell 5.1 Notice:** `specify-cli v1.4.9` warns that Windows PowerShell 5.1 script support will be deprecated in the next point release; using `--script py` provides `.specify/scripts/python/` for Windows/Linux/WSL parity.
3. **Temp-Dir Probe:** Probing `specify init` in `%TEMP%\spec-kit-probe` confirmed zero `.git` creation and zero overwrite of `AGENTS.md` when `.specify/` is selectively integrated.
4. **Roadmap Audit:** Identified 5 inconsistencies in Stage 01 docs (stale `PROJECT_STATUS.md` branch, `AGENTS.md` stage/Python version, `BRANCH_PLAN.md` numbering/names, 30-vs-35 module grouping in `FEATURE_CATALOG.md`, and 14-skill schema uniformity).
