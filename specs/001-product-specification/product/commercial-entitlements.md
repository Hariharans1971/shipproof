# SPEC-001: Commercial Entitlements & 5-Tier Model

*(All tier limits, quotas, and packaging structures are **commercial hypotheses** pending market validation. Prices and payment providers are intentionally **not** finalized in `SPEC-001`.)*

## 1. Proposed 5-Tier Entitlement Matrix

| Dimension | 1. Free | 2. Individual Pro | 3. Agency | 4. Business | 5. Enterprise |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Projects** | Capped (e.g., 1) | Capped (e.g., 5) | Multi-project bundle | High / scalable | Unlimited |
| **Workspaces** | 1 personal | 1–2 | Multi-workspace | Multi-team | Unlimited |
| **Developer Seats** | 1 | 1–3 | Bundled team seats | Team seats + add-ons | Custom |
| **Client Reviewer Access** | None | Limited guest | **Free project-scoped guests** (capped/expirable) | Project-scoped guests | Unlimited + custom |
| **Assessments & QA Runs** | Monthly cap | Monthly credits | Pooled agency runs | High-volume / CI gates | Custom SLA |
| **Artifact Storage & Retention** | Minimal / short TTL | Standard (e.g., 90d) | Extended (e.g., 1y) | Extended + archive | Custom / Legal Hold |
| **Evidence Exports (Passport)** | Summary only | JSON / PDF v1 | Branded / Signed v2 | Signed v2 + bulk | Custom + API |
| **Monitoring Frequency** | None | None | Daily/hourly (Beta) | High-frequency | Custom |
| **AI Usage (Tokens/Guidance)** | Basic cap | Standard cap | Pooled agency cap | High cap | BYOK / Custom ZDR |
| **Integrations** | 1 GitHub repo | GitHub | GitHub + CI Gates | + Linear/Jira/Slack | Full + Custom |
| **Enterprise Controls** | Basic RBAC | Basic RBAC | Project RBAC + Audit | Team RBAC + Audit | SSO/SCIM, Dedicated DB, Residency |

## 2. Quota Exhaustion & Upgrade/Downgrade Rules
- **Soft Warning:** Notify `Tenant Owner` at 80% quota consumption.
- **Exhaustion (`100%`):** Gracefully block new metered QA/AI runs with an upgrade CTA while **preserving read-only access** to all existing findings, Assurance Graphs, and Evidence Passports (`BR-033`).
- **Billing Transparency:** Real-time usage counters visible to `Tenant Owner`/`Admin` under `/w/[slug]/billing`.
