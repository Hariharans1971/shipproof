# ShipProof — Acceptance Criteria (Stage 01 & MVP)

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## 1. Stage 01 Acceptance Criteria (Current)

- [x] Workspace, branch (`docs/001-product-research`), and existing files inspected.
- [x] Source-backed competitor research completed (including Strix deep-dive) with no fabricated claims.
- [x] 20 open-source engineering references reviewed and license-checked.
- [x] Multi-tenant PostgreSQL, S3 storage, Auth/RBAC, Security/Privacy, and AI Governance documented.
- [x] All required `docs/` and root governance files created, plus canonical `AGENTS.md`, tool-specific instructions, and reusable `.agents/skills/`.
- [x] Internal markdown links and cross-document consistency validated.
- [x] Zero application/infra code implemented in Stage 01.

---

## 2. MVP (`v0.1.0` – `v0.3.0`) Acceptance Criteria

- **`v0.1.0`:** Turborepo + FastAPI + Next.js + Docker Compose boots cleanly; Clerk auth verified server-side; tenant provisioning creates `tenant_<id>` schema; cross-tenant isolation test passes; S3 presigned upload/download works with SeaweedFS/RustFS.
- **`v0.2.0`:** Connecting a GitHub repo profiles stack/routes and renders an interactive React Flow Trust Map; uploading a PRD extracts requirements and flags at least 1 simulated missing/stubbed feature.
- **`v0.3.0`:** `pip-audit`/static checks + Playwright smoke QA + Guided Manual QA feed into Unified Findings; Release-Readiness Gate computes `Ready`/`Conditional`/`Blocked`; Trust Evidence Passport exports as JSON/PDF with scope & disclaimer.
