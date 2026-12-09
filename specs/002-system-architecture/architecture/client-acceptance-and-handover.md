# Client Acceptance & Handover Architecture (Diagram 14)

**Requirements:** `SPEC-002-AR-007`, `SPEC-002-AR-009` | **Modules:** `MOD-20`, `MOD-21`

```mermaid
sequenceDiagram
    participant Ag as Agency (Owner / PM)
    participant API as apps/api (RBAC + Audit)
    participant CR as Client Reviewer (is_billable_seat=false)
    participant S3 as Private Object Storage

    Ag->>API: Invite Client Reviewer (Project-Scoped, TTL)
    API-->>CR: Expiring /invite/[token]
    CR->>API: Authenticate & Review Disclosed Findings / Passports
    API->>S3: Issue Short-Lived Presigned GET URL (Audit Logged)
    CR->>API: Submit Acceptance Verdict / Change Request (BR-020)
    Ag->>API: Complete Handover Checklist & Secret-Rotation Reminder (BR-021)
    Ag->>API: Export Checksummed Handover Bundle (Keys Only, 0 Secrets)
```

- **Commercial & Legal Guardrails:** `Client Reviewer` consumes `0` paid developer seats (`BR-004`). ShipProof never executes automatic external repo/credential transfers (`BR-021`) and never issues legal certification (`BR-020`). Expired/revoked guests receive `403` immediately while preserving historical sign-off records.
