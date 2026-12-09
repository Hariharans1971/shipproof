# SPEC-001: Public Website Page Inventory (13 Categories)

All 13 public website page categories and their expanded routes are unauthenticated (except auth entry redirects), responsive (mobile/tablet/desktop), and WCAG 2.1/2.2 AA accessible, with explicit `loading` and `error` states.

| # | Category | Routes | Purpose & Target Audience | Content Sections & Primary Actions | SEO & Auth |
| :- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Homepage** | `/` | Value prop (*Build with any AI. Verify independently. Ship with evidence.*); all visitors. | Hero, 19-step workflow preview, Passport preview, CTAs (`Start Free`, `Book Demo`). | Indexable, OpenGraph; Public |
| 2 | **Product Overview** | `/product` | End-to-end platform architecture & Assurance Graph; buyers/founders/eng. | Platform pillars, Trust Map/Passport overview, CTA (`Explore Features`). | Indexable; Public |
| 3 | **Features** | `/features`, `/features/[slug]` | Deep-dive into core modules (Promise-to-Product, QA, Security, Passport, Handover). | Capability breakdown, evidence screenshots, CTA (`Try on Your Repo`). | Indexable; Public |
| 4 | **Solutions** | `/solutions`, `/solutions/[persona]` | Tailored pages for Agencies, Founders, Engineering Teams, Buyers, Enterprises. | Persona pain points, workflows, tier fit, CTA (`See Agency Pilot`). | Indexable; Public |
| 5 | **How It Works** | `/how-it-works` | Step-by-step assurance lifecycle from repo connect to Evidence Passport. | Interactive lifecycle steps, defensive-only assurance note, CTA. | Indexable; Public |
| 6 | **Pricing** | `/pricing` | 5-tier model (`Free`, `Individual Pro`, `Agency`, `Business`, `Enterprise`) & quota transparency. | Tier comparison matrix, FAQ, `Client Reviewer` free-guest note, CTAs. | Indexable; Public |
| 7 | **Documentation** | `/docs`, `/docs/[...slug]` | Public guides for onboarding, GitHub App, Assurance Graph, Passports. | Searchable sidebar, markdown guides, API overview. | Indexable; Public |
| 8 | **Integrations** | `/integrations` | GitHub, CI/CD gates, Linear, Jira, Slack, AI Gateway providers. | Integration cards, least-privilege permission scopes, CTA. | Indexable; Public |
| 9 | **Security & Trust** | `/security` | Defensive assurance commitment, tenant isolation, private S3, ZDR AI rules. | Security posture, non-exploitation pledge, vulnerability reporting link. | Indexable; Public |
| 10 | **About** | `/about` | Mission, engineering governance principles, team/company background. | Vision, open-standards commitment, contact CTA. | Indexable; Public |
| 11 | **Contact** | `/contact` | Sales, agency pilot inquiries, support, security contact. | Validated contact form, response SLA note, error/success states. | Indexable; Public |
| 12 | **Legal Pages** | `/legal/terms`, `/legal/privacy` | Terms of Service, Privacy Policy, data retention & disclaimer notices. | Versioned legal text, effective date, print-friendly layout. | Indexable; Public |
| 13 | **Auth Entry, Invites & Errors** | `/sign-in`, `/sign-up`, `/recover-account`, `/invite/[token]`, `/404`, `/500` | Identity provider auth entry (proposed `ADR-003`), account recovery, invitation acceptance/expired-invite state, graceful error pages. | Auth form, OAuth buttons, recovery link, invite validation, error fallback CTA. | `noindex` on auth/invites/errors |
