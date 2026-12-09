# ShipProof — Specification Framework Comparison

**Research Date:** 2026-12-09  
**Selected Framework:** `github/spec-kit` (`v1.4.9`, MIT License) adapted for ShipProof  
**Status:** Approved in `SPEC-000` Phase A

---

## 1. Framework Evaluation Matrix

| Criterion | `github/spec-kit` (`v1.4.9`) | `Fission-AI/OpenSpec` | Repo-Native Markdown SDD |
| :--- | :--- | :--- | :--- |
| **Official Repo & License** | `https://github.com/github/spec-kit` (MIT) | `https://github.com/Fission-AI/OpenSpec` (MIT) | N/A |
| **Windows PowerShell Support** | Native `.ps1` scripts (`--script ps`); recent upstream scripts lean toward PS7+ vs WinPS 5.1 | Cross-platform Node CLI (`@fission-ai/openspec`) | 100% OS-agnostic |
| **Linux & WSL Compatibility** | Native `.sh` scripts | Cross-platform Node CLI | 100% OS-agnostic |
| **Supported AI Agents** | Copilot, Claude, Cursor, Antigravity/Gemini, etc. | 40+ agents via `openspec init` | Any agent reading `AGENTS.md` |
| **Prerequisites** | Python 3.11+ & `uv` (installed: Python 3.13.1, `uv 0.12.4`) | Node.js & npm | Git + Markdown only |
| **Constitution Support** | First-class `.specify/memory/constitution.md` | Optional `openspec/config.yaml` | Manual `CONSTITUTION.md` |
| **Lifecycle & Traceability** | `constitution → specify → clarify → plan → tasks → analyze → implement` | `explore → propose → build → archive` (fluid delta specs) | Manual |
| **Branch & Change Mgmt** | Spec-per-folder (`specs/NNN-slug/`) + branch helpers | `openspec/changes/` folders | Manual |
| **Overwrite Risk** | Moderate if `init --here` run blindly; **Mitigated** by probing in temp dir first | Moderate if `init` modifies existing agent files | Zero |
| **Portability** | High (pure Markdown artifacts) | High (pure Markdown artifacts) | Maximum |

---

## 2. Decision & Adaptation Notes

1. **`github/spec-kit` (`v1.4.9`)** is selected because it natively centers `.specify/memory/constitution.md`, aligns with ShipProof's gated SDD lifecycle, and runs cleanly on the already-installed Python 3.13 + `uv 0.12.4` toolchain.
2. **Adaptation & Antigravity (`agy`) Integration:** Spec Kit (`v1.4.9`) is configured with the official Antigravity integration (`specify integration switch agy --script py`), installing 9 official `speckit-*` skills under `.agents/skills/speckit-*/SKILL.md` (requiring Antigravity IDE `v2.0.0+` or Antigravity CLI `v1.0.0+`). ShipProof's 20 custom skills, `AGENTS.md`, `.github/copilot-instructions.md`, `.kilo/`, and `kilo.jsonc` remain intact and separate from upstream `speckit-*` skills.
3. **Unresolved Questions:** Upstream `.ps1` helper scripts in Spec Kit deprecate Windows PowerShell 5.1 in the next point release; ShipProof uses `--script py` (`.specify/scripts/python/`) and `scripts/verify_governance.py` for Windows/Linux/WSL parity. Additionally, `agy` CLI was not on `PATH` during Stage 01/SPEC-000 verification, so Antigravity IDE version is inferred from the active runtime environment rather than `agy --version` output.
