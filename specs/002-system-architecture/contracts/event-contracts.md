# Internal Domain Events & Outbound Webhook Contracts

**Requirements:** `SPEC-002-AR-010`, `SPEC-002-AR-011`

## 1. Internal Domain Events (`events.py`)

| Event Name | Producer | Consumers | Payload Invariants |
| :--- | :--- | :--- | :--- |
| `workspace.member_revoked` | `workspaces` | `auth`, `notifications` | Revokes active sessions immediately (`BR-002`, `BR-035`) |
| `revision.changed` | `integrations` / `requirements` | `assurance_graph` (`MOD-05`, `17`) | Triggers `Stale` invalidation across linked edges (`BR-007`) |
| `assessment.completed` | `worker` | `findings`, `assurance_graph`, `notifications` | Carries `job_id`, `sha`, `status` (`Succeeded`/`Inconclusive`) |
| `finding.verified_fixed` | `independent_verification` (`MOD-16`) | `findings`, `readiness` | Requires `verification_run_id` on newer SHA (`BR-015`) |
| `passport.generated` | `passports` (`MOD-19`) | `storage`, `notifications`, `acceptance` | Carries `passport_id`, `sha256`, `release_candidate_id` |
| `quota.threshold_reached` | `billing` (`MOD-33`) | `notifications` | Emits `80%` soft warning or `100%` block (`BR-033`) |

## 2. Outbound & Inbound Webhooks

- **Verification:** HMAC-SHA256 signature header (`X-ShipProof-Signature`) + timestamp replay window (`<= 5m`).
- **Redaction (`BR-032`):** Outbound webhooks never include raw source code, secrets, or unauthenticated artifact URLs; target URLs must pass SSRF validation.
