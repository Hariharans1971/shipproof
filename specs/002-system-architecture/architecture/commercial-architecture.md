# Commercial & Entitlements Architecture

**Requirements:** `SPEC-002-AR-017`, `SPEC-002-AR-023` | **Modules:** `MOD-25`, `MOD-33`

- **5-Tier Model (Unfinalized Hypotheses):** `Free`, `Individual Pro`, `Agency`, `Business`, `Enterprise` stored in `platform.plan_tiers` and `platform.workspace_entitlements`.
- **Seat & Quota Enforcement (Business Rules vs. Provisional Policies):**
  - **Approved Business Rules:** Paid developer seats exclude `Client Reviewer` guests (`is_billable_seat = false`, `BR-004`); quota exhaustion blocks new metered runs while preserving read access to existing findings, Assurance Graphs, and Passports (`BR-033`).
  - **Provisional Architecture Policies (Not Yet Finalized):** `80%` soft warning notification, `100%` metered block (`402`/`429`), and subscription grace-period handling are provisional design policies; exact numeric quotas and prices remain unfinalized hypotheses (`SPEC-056`, `SPEC-057`).
  - **Clerk Guest MAU Uncertainty (`ARCH-RISK-006`):** Free `Client Reviewer` seats may still incur external IdP MAU charges; `AuthProvider` abstraction allows switching guest auth if MAU costs spike.
- **Payment-Provider Abstraction (`SPEC-056`):** `BillingProvider` adapter isolates future payment processor webhooks (idempotent via `webhook_event_id`, signature-verified) without committing to a vendor in `SPEC-002`.
