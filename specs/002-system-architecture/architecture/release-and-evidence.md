# Release Readiness & Evidence Passport Architecture (Diagram 13)

**Requirements:** `SPEC-002-AR-009`, `SPEC-002-AR-021`, `SPEC-002-AR-022` | **Modules:** `MOD-18`, `MOD-19`

```mermaid
flowchart TB
    RC["ReleaseCandidate (SHA + TargetEnv)"] --> Eval["Deterministic Policy Gate Evaluator (MOD-18)"]
    Eval -->|"Open Crit/High or Missing Req"| NotReady["Not ready"]
    Eval -->|"Any Stale / Expired / Inconclusive / Conflicting"| Insuff["Insufficient evidence"]
    Eval -->|"All Pass + Active Exceptions"| ReadyEx["Ready with approved exceptions"]
    Eval -->|"All Gates Pass + All Fresh"| Ready["Ready (Never AI-Only)"]
    RC --> Gen["Generate Evidence Passport (v1 JSON/PDF, v2 Signed)"]
    Gen --> Store["Private Object Storage (SHA-256) + PG Ledger"]
    Store --> Share["Expiring / Revocable Share Links + Access Log"]
```

- **Tamper-Evident vs. Live Validity:** Passports are point-in-time snapshots with SHA-256 checksums (`v1`) and cryptographic signatures (`v2`), plus the mandatory non-certification disclaimer (`BR-019`). If later changes mark underlying evidence `Stale`, the historical Passport remains intact while displaying a live `Underlying Evidence No Longer Current` indicator (`SPEC-001-AC-022`).
