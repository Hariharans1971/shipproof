# ShipProof — Market Research & Strix Deep-Dive

**Research Date:** 2026-12-09  
**Version:** 0.0.1 (Stage 01)

---

## 1. Market Landscape Synthesis

The software assurance market (63 competitors tracked in [`COMPETITOR_MATRIX.md`](./COMPETITOR_MATRIX.md)) is currently fragmented across six primary silos plus cloud/release/governance adjacencies:
1. **AppSec & Supply Chain (SAST/SCA/ASPM/DAST):** Snyk, Aikido, Semgrep, Cycode, Checkmarx, Veracode, GHAS, Endor Labs, Socket, Wiz, Trivy, Mend.io, GitLab Ultimate, Qualys TotalAppSec.
2. **AI Code Review & Static Quality:** CodeRabbit, Qodo, Greptile, SonarQube, Codacy, DeepSource, GitHub Copilot Code Review.
3. **AI & Automated QA / Visual / API Testing:** TestSprite, QA.tech, Octomind, BrowserStack, TestRail, Postman, Playwright, Applitools, Cypress, Katalon, Bugster, LambdaTest, Testim, mabl.
4. **Observability, Synthetic Monitoring & Delivery:** Sentry, Datadog, New Relic, Checkly, Harness, Lighthouse, Grafana, PagerDuty, Better Stack, LaunchDarkly.
5. **Compliance, Requirements & Governance:** Vanta, Drata, Sprinto, Jama Connect, Linear, Productboard, Jira, OneTrust.
6. **AI Application Eval, Gateway & Governance:** LangSmith, Langfuse, Braintrust, Promptfoo, DeepEval, Ragas, Arize Phoenix, Helicone, Fiddler AI.

**Observed Market Convergence & Gap:**  
While many vendors are expanding horizontally (e.g., Cycode and Checkmarx adding ASPM graphs, Semgrep and Snyk adding AI triage/guardrails, TestSprite and QA.tech adding spec-to-test agents, and Vanta/Drata adding Trust Centers), we did not find public documentation of a single commercial platform that combines **Promise-to-Product requirement verification**, **defensive security + functional QA**, and **client acceptance / software handover passports** for both technical teams and nontechnical buyers. *(Note: Absence of public documentation does not prove no competitor offers or is building an adjacent workflow; this remains an ongoing market-monitoring item.)*

---

## 2. Evidence Classification Standard

Throughout our research, claims are separated into:
- **Verified Capabilities:** Functionality observed in official documentation, CLI/SDK docs, or pricing pages.
- **Marketing Claims:** Vendor positioning statements (e.g., "85% fewer false positives", "human-like testing") not independently benchmarked by ShipProof.
- **Assumptions:** Reasonable inferences flagged for validation (e.g., enterprise quote-based contracts).
- **Unresolved Questions:** Items where public documentation was insufficient or gated behind sales calls.

---

## 2. Deep-Dive Study: Strix (`usestrix/strix` / `strix.ai`)

Per Stage 01 governance, we studied Strix's publicly documented architecture, evidence management, assessment lifecycle, privacy controls, and commercial positioning. **ShipProof explicitly excludes Strix's autonomous active exploitation model.**

| Dimension | Strix Publicly Documented Approach | ShipProof Design Takeaway |
| :--- | :--- | :--- |
| **Architecture Principles** | Multi-agent coordination graph (Manager Agent + specialized Worker Agents) executing inside isolated Docker containers with LLM-agnostic routing (OpenRouter, OpenAI, Anthropic, Vertex, Bedrock). | Adopt **isolated containerized workers** and **LLM-agnostic routing**, but use deterministic pipelines + defensive checks rather than autonomous offensive agents. |
| **Assessment Lifecycle** | Recon/Scoping → Active Exploitation & PoC Validation → Auto-Fix PRs (with opt-in human approval in v1.8.0+) → Compliance-ready reporting. | Adopt **structured lifecycle stages** and **opt-in human approval gates**, replacing active exploitation with **defensive static/dependency checks + functional Playwright QA + Promise-to-Product verification**. |
| **Evidence Management** | Anchors findings to reproducible artifacts (terminal/browser logs, structured `strix_runs/` records, code diffs) to reduce false-positive noise. | Adopt **artifact-backed evidence** (Playwright traces, screenshots, SARIF/pip-audit JSON, checksummed S3 objects) linked in an **Application Assurance Graph**. |
| **Privacy Controls** | Open-source local CLI (Apache-2.0, BYO-LLM) vs. Hosted Cloud vs. Enterprise VPC/on-prem, BYOK, SSO/SCIM. | Enforce **tenant-isolated schemas**, **private S3 storage**, **ZDR-capable LLM routing**, and strict **no-training** data boundaries from Day 1. |
| **Commercial Positioning** | Hybrid OSS + Pro ($29/dev/mo + pentest credits, free re-tests) + Enterprise custom. Positioned for authorized offensive pentesting. | Position ShipProof as **defensive, holistic application assurance & release readiness**—broader than pentesting, safe for buyers, founders, agencies, and enterprises. |

---

## 3. Strategic Differentiation for ShipProof

1. **Promise-to-Product Verification:** Competitors test code or infrastructure in isolation; ShipProof verifies software against its *stated requirements*.
2. **Defensive-First & Safe:** Zero autonomous exploitation or unrestricted live-target attacks.
3. **Controlled Safe Fix Sandbox:** Candidate fixes are verified via independent regression testing before human approval.
4. **Trust Evidence Passport & Client Handover:** Turns technical verification into a commercial acceptance artifact for buyers, founders, and agencies.
