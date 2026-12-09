# MOD-33: Billing

1. **Module ID & Name:** `MOD-33` — Billing
2. **Business Objective:** Manage the 5-tier subscription model (`Free`, `Individual Pro`, `Agency`, `Business`, `Enterprise`), usage metering, quota enforcement, and billing transparency via a provider-independent adapter.
3. **Problems Addressed:** Uncontrolled LLM/QA compute spend and lack of transparent usage visibility.
4. **Target Personas:** Tenant owners, freelancers, agencies, business/enterprise buyers.
5. **Scope:** Subscription plans, provider-independent payment adapter, usage metering (projects, seats, QA runs, storage, exports, AI tokens), quota enforcement, invoices.
6. **Out-of-Scope:** Finalizing a specific payment processor during `SPEC-001` (deferred to `SPEC-056`).
7. **Core Features:** `MOD-33-FEAT-001` (5-tier plan & subscription management), `MOD-33-FEAT-002` (Usage metering, quotas & transparency dashboard).
8. **Supporting Features:** `MOD-33-FEAT-003` (Upgrade/downgrade & quota-exhaustion handling).
9. **Stable Feature IDs:** `MOD-33-FEAT-001`–`MOD-33-FEAT-003`.
10. **User Stories:** As a Tenant Owner, I want real-time visibility into QA runs, storage, and AI token usage so I never get surprise overage charges.
11. **Functional Requirements:** `SPEC-001-FR-033` — System shall enforce tier entitlements via a provider-independent billing adapter, expose real-time quota usage, and exclude `Client Reviewer` guests from paid developer seat counts.
12. **Non-Functional Requirements:** `SPEC-001-NFR-015` (Cost transparency), `SPEC-001-NFR-016` (Auditability).
13. **Business Rules:** `BR-004` (`Client Reviewer` guests do not consume paid developer seats); `BR-033` (Quota exhaustion blocks new metered runs gracefully while preserving read access to existing evidence).
14. **Required Inputs:** Plan selection, usage events, billing webhook events.
15. **Expected Outputs:** Active `Subscription`, usage counters, invoices, quota gate decisions.
16. **User Workflows:** View usage → Hit soft warning (80%) → Upgrade plan or wait for reset → Downgrade (graceful read-only excess handling).
17. **Conceptual Data Entities:** `SubscriptionPlan`, `TenantSubscription`, `UsageMeter`, `InvoiceRecord`.
18. **Roles & Permissions:** `Tenant Owner` manages billing/upgrades; `Admin` views usage; `Developer`/`Viewer` blocked from billing mutations.
19. **Dependencies:** `MOD-02`, `MOD-26`, `SPEC-056`, `SPEC-057`.
20. **Failure & Recovery States:** Payment failure → grace period before downgrade to `Free` read-only limits; never delete customer evidence immediately on lapse.
21. **Security Requirements:** Signed billing webhooks, zero cardholder data stored in ShipProof DB.
22. **Privacy Requirements:** Isolate billing records strictly to `Tenant Owner` / authorized billing contacts.
23. **Accessibility Requirements:** Accessible plan comparison and usage progress bars.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD33-01` — Exceeding QA/AI quota blocks new runs cleanly with upgrade CTA while keeping existing Passports readable; `Client Reviewer` does not increment paid seat count.
25. **Verification Methods:** `Pytest` quota & webhook state-machine tests.
26. **Success Metrics:** Trial-to-paid conversion & zero unbilled compute overruns.
27. **Implementation Spec Mapping:** `SPEC-056`, `SPEC-057`.
28. **Release Mapping:** `v0.8.0`.
29. **Classification:** **Beta**.
30. **Open Questions:** Exact numeric tier limits and prices (hypotheses pending pilot validation).
