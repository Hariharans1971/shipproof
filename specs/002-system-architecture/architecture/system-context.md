# System Context Architecture (Diagram 1)

**Requirements:** `SPEC-002-AR-001`, `SPEC-002-AR-006`, `SPEC-002-AR-020` | **Status:** `Proposed` (`SPEC-002`)

```mermaid
flowchart TB
    Founders["Founders, Devs, QA, Sec, PMs, Release Mgrs"] -->|"HTTPS"| ShipProof["ShipProof SaaS Platform"]
    Clients["Client Reviewers & Auditors (Scoped Guests)"] -->|"HTTPS (Expiring/Scoped)"| ShipProof
    Ops["Platform Administrators (/admin)"] -->|"MFA + Audited Ops"| ShipProof
    ShipProof -->|"AuthN / JWKS"| IdP["Identity Provider (Clerk, Proposed)"]
    ShipProof -->|"Read-Only Repo & PR Checks"| GitHub["GitHub / Git Providers & Trackers"]
    ShipProof -->|"ZDR Fail-Closed HTTPS"| AI["External/Local LLM Providers"]
    ShipProof -->|"Authorized Staging URLs (SSRF-Blocked)"| Target["Customer Staging / Preview App"]
    ShipProof -->|"Payment Adapter (SPEC-056)"| Billing["Future Billing Provider"]
```

- **Trust Boundaries:** Customer repositories, uploaded PRDs/SOWs, SARIF files, external webhooks, and LLM responses are all **untrusted inputs**. Customer staging targets require explicit ownership attestation (`BR-005`) and SSRF egress blocks.
