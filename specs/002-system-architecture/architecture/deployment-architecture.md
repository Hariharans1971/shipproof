# Deployment Architecture (Diagrams 16–19)

**Requirements:** `SPEC-002-AR-003`, `SPEC-002-AR-004`, `SPEC-002-AR-015` | **Reference:** [`research/infrastructure-evaluation.md`](../research/infrastructure-evaluation.md)

## 1. Local Development Topology (Diagram 16 — `SPEC-004`)
```mermaid
flowchart LR
    Dev["Developer (Windows/Mac/Linux)"] --> Web["Next.js Dev (pnpm dev)"]
    Web --> API["FastAPI (uv / Docker)"]
    API --> PG[("Docker PostgreSQL 16+")]
    API --> Valkey[("Docker Valkey")]
    API --> S3[("Docker SeaweedFS")]
    Valkey --> Worker["Linux Docker Celery + Playwright"]
    API --> MockAI["Deterministic MockAIProvider"]
```
- **Cost & Isolation:** Zero cloud spend; Linux Docker worker container avoids Windows Celery `prefork` issues.

## 2. Development Preview & Staging Topology (Diagram 17 — `SPEC-035`)
```mermaid
flowchart LR
    PR["PR / develop"] --> PrevWeb["Vercel / Render Staging Web"]
    PrevWeb --> StgAPI["Render / ECS Staging API"]
    StgAPI --> StgPG[("Managed Staging PG (PITR)")]
    StgAPI --> StgValkey[("Managed Staging Valkey")]
    StgAPI --> StgS3[("Staging R2 / S3 Bucket")]
    StgValkey --> StgW["Isolated Staging Worker (SSRF Egress Block)"]
```
- **Dev Preview:** Ephemeral PR preview URLs using synthetic fixtures and zero production secrets. **Staging:** Mirrors production topology, OTel, and restore drills.

## 3. Initial Production Topology (Diagram 18 — `SPEC-068`)
```mermaid
flowchart TB
    Users["Users & Client Reviewers"] --> Vercel["Vercel (apps/web)"]
    Vercel -->|"/api/v1 + Clerk JWT"| RenderAPI["Render / ECS API (apps/api)"]
    RenderAPI --> ProdPG[("Managed PostgreSQL + PITR")]
    RenderAPI --> ProdValkey[("Managed Valkey")]
    RenderAPI --> ProdR2[("Cloudflare R2 / AWS S3 (Private)")]
    ProdValkey --> RenderW["Isolated Worker Pool (apps/worker)"]
    RenderAPI -->|"ZDR Fail-Closed"| LLM["Approved LLM Providers"]
```

## 4. Enterprise Production Topology (Diagram 19 — `SPEC-062`–`064`)
```mermaid
flowchart TB
    EntUsers["Enterprise Users (SAML/OIDC SSO)"] --> Edge["Regional Edge / WAF"]
    Edge --> ECS["AWS ECS / EKS (API + Dedicated Worker Pools)"]
    ECS --> EntRDS[("Dedicated-DB RDS + Shared Platform RDS")]
    ECS --> EntValkey[("Managed Valkey Cluster")]
    ECS --> EntS3[("Regional AWS S3 (KMS + Object Lock)")]
```
- **Environment Separation:** Distinct accounts/projects, DBs, buckets, secrets, and OpenTofu state per environment. Zero cloud provisioning in `SPEC-002`.
