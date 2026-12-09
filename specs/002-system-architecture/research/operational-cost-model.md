# SPEC-002 Phase A.1: Transparent Operational Cost Planning Scenarios

*(All scenarios below are **planning scenarios**, not verified capacity limits or vendor quotations. Free tiers are **never** assumed permanent or sufficient for production.)*

## 1. Workload Assumptions (Per Active Workspace / Month)

- **Users:** `4` active internal seats + `2` `Client Reviewer` guests (`6` MAUs).
- **Assessments:** `20` discovery/SAST/QA runs/month; `~50 MB` trace/screenshot/Passport artifacts added/month (`~500 MB` retained).
- **LLM Usage:** `~500k` input tokens + `~100k` output tokens/month (tiered routing: 80% fast/cheap model, 20% frontier model).
- **Worker Compute:** `~60` container-minutes/month of isolated Playwright/scanner execution.

## 2. Planning Scenarios (`10`, `100`, `1,000` Active Workspaces)

| Cost Component | 10 Workspaces (Early Pilot) | 100 Workspaces (Growth) | 1,000 Workspaces (Scale) | Primary Cost Control Lever |
| :--- | :--- | :--- | :--- | :--- |
| **Web (`apps/web`)** | Pro tier (~$20–$40/mo) | Pro/Team + bandwidth (~$50–$150/mo) | Team/Enterprise edge (~$250–$600/mo) | Static/ISR caching on 13 public categories |
| **API & Workers** | 2–3 small instances (~$50–$100/mo) | Scaled API + worker pool (~$300–$700/mo) | Autoscaling ECS/Render pools (~$2,000–$4,500/mo) | PR-scoped regression (`MOD-17`) + strict timeouts |
| **Managed PostgreSQL** | Single starter instance (~$30–$60/mo) | High-RAM primary + PITR (~$150–$350/mo) | Primary + read replica + Ent `dedicated_db` (~$1,000–$3,000/mo) | Single shared DB until Enterprise `dedicated_db` |
| **Managed Valkey** | Small managed node (~$15–$30/mo) | HA managed node (~$50–$120/mo) | HA cluster (~$200–$500/mo) | Store durable job state in PostgreSQL, not Valkey |
| **Object Storage (R2/S3)** | ~5 GB (~$1–$5/mo) | ~50 GB (~$5–$25/mo) | ~500 GB (~$20–$150/mo; R2 zero egress) | Tiered retention TTLs + trace compression |
| **AI Gateway (Tokens)** | ~6M tokens (~$10–$30/mo) | ~60M tokens (~$100–$300/mo) | ~600M tokens (~$1,000–$3,000/mo) | Per-tenant token quotas (`BR-033`) + caching |
| **Auth (Clerk MAUs)** | ~60 MAUs (base plan ~$25/mo) | ~600 MAUs (~$25–$100/mo) | ~6,000 MAUs (MAU + Org tier ~$200–$800/mo) | Monitor `Client Reviewer` guest MAU impact (`ARCH-RISK-006`) |
| **Illustrative Monthly Range** | **~$150–$290/mo** | **~$680–$1,745/mo** | **~$4,670–$12,050/mo** | Validate actual unit burn during Pilot telemetry |
