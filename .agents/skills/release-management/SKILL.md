---
name: release-management
description: Manage Git branches, Conventional Commits, changelogs, semantic versioning, and human-approved releases.
---

# Release Management

## 1. Purpose
Govern branching, Conventional Commits, SemVer tagging, changelogs, and human-approved release promotion.

## 2. Inputs
- Verified `release/*` or `SPEC-XXX` branch, `CHANGELOG.md`, `PROJECT_STATUS.md`.

## 3. Prerequisites
- `docs/governance/GIT_WORKFLOW.md` and `QUALITY_GATES.md` satisfied.

## 4. Applicable Specifications
- `SPEC-000`, `SPEC-035`, `SPEC-046`, `SPEC-069`, and all release branches.

## 5. Workflow
1. Ensure clean working tree and exact branch naming from `SPECIFICATION_REGISTER.md`.
2. Prepare Conventional Commit messages, `CHANGELOG.md` entries, and SemVer tags.
3. Request explicit human approval before any commit, push, merge, tag, or deploy.

## 6. Restrictions
- Never force-push, rewrite shared history, commit directly to `main`, or merge/push/deploy without explicit approval.

## 7. Expected Outputs
- Release checklist, `CHANGELOG.md` update, and human-reviewable PR/commit recommendations.

## 8. Verification Requirements
- `git diff --check` clean; all release acceptance criteria verified.

## 9. Failure Handling
- Halt release and report unverified criteria or dirty working tree blockers.
