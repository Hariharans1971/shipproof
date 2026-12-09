# ShipProof — Business Model & Commercial Strategy

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## 1. Commercial Positioning

ShipProof bridges the gap between developer-only AppSec/QA tools (Snyk, Aikido, TestSprite) and expensive enterprise compliance/audit platforms (Vanta, Drata, manual pentest firms). It monetizes **assurance outcomes**—specifically, verifying software readiness and generating portable release evidence.

---

## 2. Target Pricing Tiers (Proposed 5-Tier Model — Hypotheses Pending Validation)

| Tier | Target Customer | Pricing Model (Hypothesis) | Key Entitlements & Quota Dimensions |
| :--- | :--- | :--- | :--- |
| **1. Free** | Students, individual developers, OSS | $0 / month (quota-capped) | Limited active projects, discovery & Trust Map, basic static quality/dependency checks, capped exports. |
| **2. Individual Pro** | Freelancers, indie creators, solo founders | Subscription + usage credits (TBD) | Multiple projects, Promise-to-Product, Playwright QA runs, Guided Manual QA, Evidence Passport v1 exports, capped AI tokens & storage. |
| **3. Agency** | Software development agencies | Seat + project bundle (TBD) | Multi-workspace management, **Client Acceptance Workspace** (project-scoped guest `Client Reviewer` access with expiration/revocation), **Software Ownership & Handover**, Modular Test Packs. |
| **4. Business** | SaaS companies, product/QA/eng teams | Team seats + usage tiers (TBD) | CI/CD release gates, Change Intelligence, Independent Regression, higher retention/storage/monitoring quotas, team RBAC. |
| **5. Enterprise** | Regulated enterprises, IT departments | Custom annual contract | Unlimited workspaces, SSO/SCIM, dedicated-DB option, AI Governance & Compliance Evidence, ZDR routing controls, custom SLAs. |

> **Client Reviewer Rule:** `Client Reviewer` guest accounts do **not** consume paid developer seats; they operate under project-scoped access with configurable limits, expiration, revocation, and audit logging. Payment provider selection is deferred to `SPEC-056`.

---

## 3. Unit Economics & Cost Controls

- **LLM Cost Management:** Provider-independent routing (OpenRouter/OpenAI/Anthropic/Gemini/local) using tiered models (fast/cheap models for extraction/triage, frontier models only for complex reasoning), strict per-tenant token budgets, and response caching.
- **Compute Cost Management:** Ephemeral sandboxed Playwright/worker runs with strict timeouts, concurrency caps per tier, and artifact retention policies in private object storage.
- **No "Free Forever" API Assumptions:** All third-party LLM, identity provider, and cloud infrastructure costs are modeled into tier margins from Day 1.
