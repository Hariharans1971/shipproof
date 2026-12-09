# SPEC-002 Phase A: Billing & Commercial Architecture Evaluation (Domain N)

- **Scope Boundary:** Pricing numbers, tier limits, and payment processor selection remain **unfinalized** (`SPEC-001` hypotheses; payment processor deferred to `SPEC-056`).
- **Provider-Independent Entitlement Architecture (`MOD-33`):**
  - Store `PlanTier` (`Free`, `Individual Pro`, `Agency`, `Business`, `Enterprise`), `WorkspaceEntitlements`, and `UsageLedger` in `platform` schema so entitlement checks never depend on external billing APIs at request time.
  - **Client Reviewer Seat Rule (`BR-004`):** `Client Reviewer` memberships are flagged `is_billable_seat = false` and excluded from paid developer seat meters while enforcing per-project guest quotas and TTLs.
- **Usage Metering, Quotas & Idempotency:**
  - Atomic usage ledger records assessment runs, storage bytes, AI tokens (`MOD-26`), and active paid seats.
  - Emit soft warning at `80%` quota; at `100%` quota gracefully block new metered runs (`402`/`429`) while preserving read access to all existing findings, Assurance Graphs, and Passports (`BR-033`).
  - Future payment webhooks (`SPEC-056`: candidates include Stripe, Paddle, Razorpay) sit behind a `BillingProvider` adapter with signature verification and `webhook_event_id` idempotency.
