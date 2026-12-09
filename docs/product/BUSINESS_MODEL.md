# ShipProof — Business Model & Commercial Strategy

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## 1. Commercial Positioning

ShipProof bridges the gap between developer-only AppSec/QA tools (Snyk, Aikido, TestSprite) and expensive enterprise compliance/audit platforms (Vanta, Drata, manual pentest firms). It monetizes **assurance outcomes**—specifically, verifying software readiness and generating portable release evidence.

---

## 2. Target Pricing Tiers (Proposed — Subject to Market Validation)

| Tier | Target Customer | Pricing Model (Indicative) | Included Value |
| :--- | :--- | :--- | :--- |
| **Starter / Free** | Individual developers, open-source | $0 / month | 1 active app, basic discovery & Trust Map, static quality/dependency summary, community support. |
| **Pro (Builder / Founder)** | Freelancers, solo founders, small teams | ~$39–$49 / month + usage credits | Up to 5 apps, Promise-to-Product verification, Automated Playwright QA runs, Guided Manual QA, Trust Evidence Passport exports. |
| **Agency / Team** | Software agencies, startups | ~$149–$249 / month (bundled seats + runs) | Multi-project workspaces, **Client Acceptance Workspace**, **Software Ownership & Handover**, Modular Test Packs, GitHub PR gates. |
| **Enterprise** | IT companies, regulated enterprises | Custom annual contract | Unlimited apps/orgs, SSO/SCIM, AI Governance & Accountability, Compliance Evidence (ASVS/SOC2/GDPR), ZDR LLM routing, dedicated SLAs. |

---

## 3. Unit Economics & Cost Controls

- **LLM Cost Management:** Provider-independent routing (OpenRouter/OpenAI/Anthropic/Gemini/local) using tiered models (fast/cheap models for extraction/triage, frontier models only for complex reasoning), strict per-tenant token budgets, and response caching.
- **Compute Cost Management:** Ephemeral sandboxed Playwright/worker runs with strict timeouts, concurrency caps per tier, and artifact retention policies in S3.
- **No "Free Forever" API Assumptions:** All third-party LLM, Clerk, and cloud infrastructure costs are modeled into tier margins from Day 1.
