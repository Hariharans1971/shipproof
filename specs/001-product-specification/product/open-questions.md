# SPEC-001: Unresolved Product & Regulatory Questions

1. **Tier Quotas & Pricing:** Exact numeric limits (projects, QA runs, storage GB, token caps) and prices for the 5-tier model require agency pilot validation (`MOD-33`).
2. **Client Reviewer Guest Caps:** Maximum concurrent free `Client Reviewer` guests per Agency/Business project (`MOD-20`, `MOD-33`).
3. **Legal & Regulatory Applicability:** Specific obligations under India's Digital Personal Data Protection (DPDP) Act, EU GDPR, and US state privacy laws for hosting third-party source code and test artifacts require qualified legal review (`MOD-28`).
4. **Payment Processor Selection:** Provider-independent billing adapter (`MOD-33`) leaves payment processor choice (e.g., Stripe vs. Paddle vs. Razorpay) deferred to `SPEC-056`.
5. **Architecture Deferrals:** Database tenancy (`ADR-002`), Valkey vs. Redis, S3 provider (`ADR-005`), Clerk vs. OIDC (`ADR-003`), and AI endpoint allowlists (`ADR-004`) remain deferred to `SPEC-002`.
