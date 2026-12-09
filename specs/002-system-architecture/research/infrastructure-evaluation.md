# SPEC-002 Phase A.1: Deployment Topology & Platform Evaluation

## 1. Five Provisional Deployment Profiles

| Profile | Frontend (`apps/web`) | API & Workers (`apps/api`, `apps/worker`) | Data Plane | Key Boundaries |
| :--- | :--- | :--- | :--- | :--- |
| **1. Local Development (`SPEC-004`)** | Local Next.js (`pnpm dev`) | API local/Docker; Workers in **Linux Docker** | Docker PostgreSQL 16+, Valkey, **SeaweedFS** | Mirrors Linux worker/Playwright behavior on Windows. |
| **2. Development Preview** | Ephemeral Vercel / Render preview | Ephemeral PR API/worker or shared dev | Isolated dev DB + dev bucket prefix | Synthetic fixtures only; zero production secrets. |
| **3. Staging (`SPEC-035`)** | Staging Vercel / Render | Staging Render / AWS ECS | Managed Staging PostgreSQL, Valkey, R2/S3 | Mirrors production topology, OTel, and PITR drills. |
| **4. Initial Production (`SPEC-068`)** | **Vercel** (Next.js App Router) | **Render** (or AWS ECS Fargate) API + isolated Playwright worker | **Managed PostgreSQL** + **Managed Valkey** + **Cloudflare R2** (or S3) | Minimal ops complexity, strong isolation, zero self-hosted DB/Valkey ops. |
| **5. Enterprise-Scale Production** | Multi-region edge / VPC | **AWS ECS / EKS** with dedicated worker pools & egress NAT | Managed RDS (incl. `dedicated_db`), ElastiCache/Valkey, **AWS S3** (KMS/residency) | Supports `SPEC-062`–`064` dedicated DB & regional residency. |

## 2. Platform Comparison & Minimal Initial Topology

- **Vercel vs. Render vs. AWS:** Vercel excels for Next.js SSR/ISR; Render minimizes early DevOps for FastAPI + Celery + isolated worker containers; AWS ECS/RDS/S3 provides full Enterprise VPC/KMS/residency control at higher IaC (**OpenTofu** `MPL-2.0`) complexity.
- **Minimal Initial Production Topology:** `Vercel (apps/web)` + `Render/ECS (apps/api + apps/worker)` + `Managed PostgreSQL` + `Managed Valkey` + `Cloudflare R2 / AWS S3` + `Clerk`. Unnecessary early services (dedicated Neo4j, Kubernetes, self-hosted Sentry server) are excluded. Zero cloud resources are provisioned in Phase A.1.
