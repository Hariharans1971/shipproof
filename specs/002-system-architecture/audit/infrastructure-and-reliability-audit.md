# Infrastructure, Worker, Cost & Reliability Audit (`AUD-008`, `AUD-010`)

- **Workers & Queue:** Celery 5.x + Valkey (`BSD-3-Clause`), **at-least-once** delivery + PostgreSQL idempotency keys, JSON serialization, Linux Docker workers on Windows (`SPEC-004`). Broker/worker compatibility deferred to `SPEC-004`/`015`.
- **5 Environment Profiles:** `Local Dev` (Docker + `MockAIProvider`, `$0` cloud), `Dev Preview`, `Staging` (`SPEC-035`), `Initial Prod` (Vercel + Render/ECS + Managed PG/Valkey + R2/S3), `Enterprise` (AWS ECS/RDS/S3).
- **Cost & Commercial (`AUD-008`):** `10` (`~$150–$290/mo`), `100` (`~$680–$1,745/mo`), and `1,000` (`~$4,670–$12,050/mo`) workspace scenarios are planning hypotheses only (not vendor quotes). Separated `BR-004`/`033` from provisional `80%`/`100%` policies; documented Clerk guest MAU uncertainty (`ARCH-RISK-006`).
- **Reliability & Recovery (`AUD-010`):** Availability targets (`>= 99.5%` Beta, `>= 99.9%` GA) are provisional design targets; PITR/WAL + `pg_dump -n` + object-storage restore verified in `SPEC-065`; `INC-001` pre-`main` release-tree check enforced in `SPEC-005`/`069`; `main` remains unreleased.
