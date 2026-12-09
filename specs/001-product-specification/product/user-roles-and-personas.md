# SPEC-001: User Roles & Customer Personas (17 Personas)

**Initial Primary Customer Segment (Pilot):** **Software Development Agencies** (`B2B-01`).
**Justification:** Agencies face immediate, recurring pain around SOW-to-delivery disputes, manual UAT overhead, and client handover friction—making them the strongest initial pilot fit for Promise-to-Product + Evidence Passport + Client Acceptance (`v0.4.0`–`v0.5.0`), while MVP (`v0.1.0`–`v0.3.0`) also serves individual founders and AI-assisted developers.

*(All willingness-to-pay, usage-frequency, and market-sizing statements below are **market hypotheses** pending pilot validation, separated from validated user pain points.)*

---

## 1. B2C Personas (6)

| ID | Persona | Goals & Problems | Current Alternatives | Primary Workflows & Role | Buying Influence & WTP (Hypothesis) | Adoption Barriers & Success Criteria |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `B2C-01` | **Students** | Learn secure/reliable building; verify capstone projects. | Manual testing, basic linters. | `MOD-01`, `03`, `04`, `06`–`08` (`Owner` Free). | User; $0 (`Free` tier). | Setup friction; completes 1st scan < 5m. |
| `B2C-02` | **Individual Developers** | Catch bugs/CVEs before shipping side projects. | GitHub Actions, Ruff, Playwright. | `MOD-03`, `06`–`08`, `13`, `18` (`Owner`). | Buyer & User; Free–Pro. | Tool fatigue; faster than manual setup. |
| `B2C-03` | **Independent Software Creators** | Ship micro-SaaS solo with confidence. | Manual QA, Sentry post-launch. | `MOD-03`, `08`, `11`–`13`, `18` (`Owner`). | Buyer & User; `Individual Pro`. | Cost sensitivity; catches release blockers. |
| `B2C-04` | **Freelancers** | Prove delivery quality to clients; reduce unpaid support. | Loom videos, spreadsheets. | `MOD-09`, `12`, `18`–`21` (`Owner`). | Buyer & User; `Individual Pro`. | Client onboarding friction; clean handover. |
| `B2C-05` | **AI-Assisted Developers** | Catch AI-generated stubs, regressions & security flaws. | Cursor/Copilot chat, CodeRabbit. | `MOD-04`–`08`, `12`, `14`, `16` (`Owner`/`Dev`). | Influencer/Buyer; Pro–Team. | False positives; catches AI stubs reliably. |
| `B2C-06` | **Startup Founders** | Audit agency/AI-built MVPs without reading code. | Expensive consultants, manual clicks. | `MOD-09`, `11`–`14`, `18`, `19` (`Owner`). | Decision Maker & Buyer; Pro–Agency. | Technical jargon; plain-English Go/No-Go. |

---

## 2. B2B Personas (11)

| ID | Persona | Goals & Problems | Current Alternatives | Primary Workflows & Role | Buying Influence & WTP (Hypothesis) | Adoption Barriers & Success Criteria |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `B2B-01` | **Software Agencies (Primary Pilot)** | Standardize QA, prove SOW delivery, streamline client sign-off & handover. | TestRail, Notion, manual QA, Jira. | `MOD-02`–`21` (`Owner`/`Admin`/`PM`). | Decision Maker & Buyer; `Agency` tier. | Client portal adoption; faster milestone sign-off. |
| `B2B-02` | **SaaS Companies** | Prevent regressions & unify QA/AppSec/release gates. | Snyk + Playwright + Linear + Vanta. | `MOD-05`–`19`, `24`, `30` (`Admin`/`Dev`). | Buyer; `Business` tier. | Integration overhead; unified release gate. |
| `B2B-03` | **Engineering Teams** | Fast PR feedback, low-noise findings, safe fixes. | GHAS, SonarQube, CodeRabbit. | `MOD-04`–`08`, `13`–`17` (`Developer`). | Daily User / Influencer; `Business`. | Noise/slow CI; actionable PR checks. |
| `B2B-04` | **QA Teams** | Replace brittle scripts; track manual + auto UAT. | TestRail, BrowserStack, Playwright. | `MOD-08`–`10`, `12`, `16`, `22`, `23` (`QA`). | Daily User / Influencer; `Business`. | Maintenance effort; trace-backed retesting. |
| `B2B-05` | **Security Reviewers** | Enforce defensive SAST/SCA/ASVS & AI ZDR policies. | Semgrep, Aikido, spreadsheets. | `MOD-06`, `13`, `15`, `26`, `28`, `29` (`Sec`). | Gatekeeper; `Business`–`Enterprise`. | Policy trust; 0 unredacted secrets/exploits. |
| `B2B-06` | **Product Managers** | Verify built software matches PRD promises. | Jira, Linear, manual UAT. | `MOD-09`, `11`, `12`, `18`, `31` (`PM`). | Influencer / Daily User; `Business`. | Requirement sync effort; clear coverage matrix. |
| `B2B-07` | **Release Managers** | Deterministic Go/No-Go verdicts with fresh evidence. | Harness, spreadsheets, release meetings. | `MOD-16`, `18`, `19`, `30`, `31` (`Rel Mgr`). | Gatekeeper; `Business`–`Enterprise`. | Stale evidence; audit-ready release gates. |
| `B2B-08` | **Enterprise Tech Departments** | Portfolio governance, SSO/SCIM, residency, compliance. | Checkmarx, Veracode, Vanta, Drata. | `MOD-26`–`35` (`Admin`/`Enterprise`). | Economic Buyer; `Enterprise` custom. | Procurement/security review; SSO & isolation. |
| `B2B-09` | **Software Buyers** | Technical due diligence before M&A or vendor payout. | $15k–$50k manual audits. | `MOD-04`, `06`, `07`, `12`, `19`, `21` (`Buyer`). | Buyer / External; Pro–Enterprise. | Repo access trust; clear risk & completeness. |
| `B2B-10` | **Client Reviewers** | Review agency deliverables & sign off milestones easily. | Email/PDFs, staging walkthroughs. | `MOD-09`, `19`, `20`, `21` (`Client Reviewer`). | External Approver (Free guest seat). | Complex UI; simple scoped UAT & sign-off. |
| `B2B-11` | **Independent Auditors** | Inspect timestamped control & verification evidence. | Zip folders, Vanta guest view. | `MOD-19`, `29`, `31` (`Auditor` read-only). | External Reviewer (Scoped). | Evidence tampering; verifiable provenance. |
