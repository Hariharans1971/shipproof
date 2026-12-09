# Backup, Disaster Recovery & Trust Boundaries (Diagrams 20 & 21)

**Requirements:** `SPEC-002-AR-016`, `SPEC-002-AR-019`, `SPEC-002-AR-020`

## 1. Backup & Disaster Recovery Architecture (Diagram 20 — `SPEC-065`)
```mermaid
flowchart LR
    PG[("PostgreSQL Primary")] -->|"Continuous WAL"| PITR["Point-in-Time Recovery Archive"]
    PG -->|"Daily Encrypted Snapshot"| Snap["Off-Site Encrypted Snapshots"]
    PG -->|"pg_dump -n tenant_<id>"| TenantExp["Per-Tenant Schema Restore / Export"]
    S3[("Private R2 / S3")] -->|"Versioning + Cross-Region Repl"| S3DR["Object Backup & Legal Hold"]
    PITR --> Drill["Quarterly / Pre-GA Restore Drill (SPEC-065)"]
```
- **Recovery Targets:** Verified in `SPEC-065` restore drills (`SPEC-001-NFR-012`), including single-tenant schema restoration without rolling back healthy tenants.

## 2. End-to-End Data Flow & Trust Boundaries (Diagram 21)
```mermaid
flowchart TB
    Untrusted["Untrusted Inputs: Repos, PRDs, SARIF, Webhooks, LLM Outputs"] -->|"Sanitize, Size/MIME Check & Redact"| Boundary["API / Worker Trust Boundary"]
    Boundary -->|"AuthN + policies.py + TenantContext"| Trusted["Trusted Core: PostgreSQL + Assurance Graph"]
    Trusted -->|"Two-Phase SHA-256"| PrivateObj["Private Object Storage (No Public Buckets)"]
    Trusted -->|"SSRF Check + Attestation (BR-005)"| Sandbox["Egress-Filtered QA Sandbox"]
```
- **Invariant:** No untrusted input may bypass `policies.py`, alter AI system prompts (`BR-013`), or trigger unrestricted network egress.
