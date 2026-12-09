# Assessment & Defensive Assurance Architecture (Diagram 12)

**Requirements:** `SPEC-002-AR-010`, `SPEC-002-AR-020` | **Modules:** `MOD-04`, `06`–`12`, `22`, `23`, `27`

```mermaid
flowchart TB
    Trigger["Authorized Trigger (UI / PR / Schedule)"] --> Gate{"Target Attested & SSRF Safe?"}
    Gate -->|"No"| Block["Fail Closed (403/422) + Audit Log"]
    Gate -->|"Yes + Quota OK"| Static["Static Sandbox: AST, SAST, SCA/pip-audit, Secrets, Quality"]
    Gate -->|"Yes + Env Attested"| Dynamic["Dynamic Sandbox: Playwright, axe-core, Lighthouse, AI Eval"]
    Static --> Norm["Normalize, Redact Secrets (BR-008) & Link Assurance Graph"]
    Dynamic -->|"Reachable"| Norm
    Dynamic -->|"Timeout / Unreachable"| Inconc["Mark Run Inconclusive (Never Passed)"]
    Norm --> Promise["Promise-to-Product Matrix (7 Canonical States)"]
```

- **Defensive-Only Boundary:** Uses authorized repositories, controlled fixtures, and approved static/functional checks only. Zero autonomous exploitation, zero unrestricted live-target scanning, and zero claims of absolute security (`BR-019`).
