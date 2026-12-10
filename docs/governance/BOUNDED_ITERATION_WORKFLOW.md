# ShipProof — Bounded Task Iteration Workflow

**Status:** Active Engineering Workflow
**Governing Standards:** [`AGENTS.md`](../../AGENTS.md) · [`.specify/memory/constitution.md`](../../.specify/memory/constitution.md) · [`AGENT_GOVERNANCE.md`](./AGENT_GOVERNANCE.md)
**Last Updated:** 2026-12-10

---

## 1. Purpose

Provide a deterministic, bounded iteration loop for executing approved tasks in `specs/<NNN>-<slug>/tasks.md` using native Antigravity capabilities (`invoke_subagent`, `run_command`, and `speckit-implement`). It adapts fresh-context execution, persistent checkpoints, and independent verification from `open-gsd/gsd-core` and `snarktank/ralph` without replacing Spec Kit, adding a second PRD/task database, or running autonomous shell loops (`ralph.sh`).

---

## 2. Mandatory Rules

1. **Single-Task Scope:** Work on **one** approved task at a time from the active `specs/<NNN>-<slug>/tasks.md`.
2. **Retry Cap:** Maximum **3 implementation attempts** per task. If attempt 3 fails verification, stop and escalate to the user.
3. **Acceptance-Criteria Grounding:** Read the task's linked `SPEC-XXX-FR/NFR/AC` entries in `spec.md` and `acceptance-criteria.md` before editing code.
4. **Canonical State Only:** Keep all task status in `specs/<NNN>-<slug>/tasks.md` and verification evidence in `specs/<NNN>-<slug>/verification.md`. Never create `.planning/`, `prd.json`, or `progress.txt`.
5. **Fresh-Context Execution:** When a task is multi-file or context-heavy, delegate implementation or independent verification to a fresh-context subagent via `invoke_subagent` with only the target task, acceptance criteria, and relevant file paths.
6. **Verify Every Attempt:** Run actual project checks (`ruff`, `mypy`, `pytest`, `pnpm lint`, `pnpm typecheck`, `vitest`, `verify_governance.py`, or spec-specific validators) after **every** implementation attempt.
7. **Evidence Before Status Change:** Never mark a task `[x]` in `tasks.md` without observed command output from the final edit. Record pass/fail/skip/blocked status honestly.
8. **Concise Persistent Lessons:** Append a 1–3 line lesson or blocker note to `specs/<NNN>-<slug>/verification.md` when a non-obvious constraint, Windows/Linux quirk, or recovery step is discovered.
9. **Stop Conditions:** Stop immediately and report to the user if:
   - Verification fails after 3 attempts.
   - A material architecture change, ratified-spec conflict, or security/privacy concern is discovered.
   - Required external credentials, Docker daemon, or permissions are unavailable.
10. **Zero Fabrication or Gate Bypass:** Never fabricate test results, relax assertions, or skip quality gates.

---

## 3. Hard Prohibitions (Never Automate)

This workflow MUST NEVER automatically perform:
- `git commit`
- `git push`
- Pull request creation or merging
- Deployments
- Destructive database operations (`DROP`, `TRUNCATE`, broad `DELETE`)
- Modifications to ratified specifications (`SPEC-000`–`SPEC-003` or any approved spec without a Change Request)
- Changes to permission, sandbox, RBAC, or security policies

---

## 4. Execution Loop (Per Task)

```text
1. Select next unchecked [ ] task in specs/<NNN>-<slug>/tasks.md
2. Read linked FR/NFR/AC in spec.md & acceptance-criteria.md
3. Attempt loop (attempt = 1..3):
   a. Implement change (directly or via fresh-context invoke_subagent)
   b. Run actual verification commands
   c. If all required checks pass -> proceed to step 4
   d. If any check fails -> record failure cause; if attempt == 3, STOP & report
4. Independent verification (separate subagent or clean check against AC)
5. Update tasks.md ([x]) + verification.md (command, exit code, concise lesson)
6. Stop and hand off before any git commit/push/merge
```
