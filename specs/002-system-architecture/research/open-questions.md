# SPEC-002 Phase A: Open Architecture Questions (For Phase B/C/D)

1. **Local Object Storage Selection (`ADR-005`):** Between **SeaweedFS** (`Apache-2.0`) and **RustFS** (`Apache-2.0`), which provides cleaner Windows/Linux Docker Compose presigned URL behavior for `SPEC-004` and `SPEC-010`?
2. **AI Gateway Implementation (`ADR-004`):** Should `ai_gateway` wrap **LiteLLM core** (`MIT`), **Pydantic AI** (`MIT`), or thin **HTTPX** provider adapters to minimize dependency surface and avoid LiteLLM commercial-proxy coupling?
3. **Production Storage Target (`ADR-005`):** **Cloudflare R2** (zero egress fees for Passport/trace downloads) vs. **AWS S3** (broadest compliance ecosystem) for initial Pilot/Beta production?
4. **Clerk `Client Reviewer` Billing Impact (`ADR-003`):** How do free project-scoped `Client Reviewer` guest accounts interact with Clerk's MAU/Organization pricing, and should guest invites use a separate lightweight signed-token flow or Clerk guest users?
5. **Schema-per-Tenant Empirical Ceiling (`ADR-002`):** At what schema count do `pg_catalog` memory and fleet Alembic migration times degrade under [`benchmark-plan.md`](./benchmark-plan.md)?
6. **Production Hosting (`SPEC-035`, `SPEC-068`):** Vercel (`apps/web`) + Render/ECS (`apps/api` + isolated `apps/worker` sandboxes) vs. single-cloud AWS ECS/RDS deployment?
