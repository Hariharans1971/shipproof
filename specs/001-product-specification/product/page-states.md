# SPEC-001: Mandatory Page UI States & Accessibility

Every public and authenticated application page must implement all applicable UI states below with WCAG 2.1/2.2 AA compliance (keyboard navigation, ARIA landmarks/live regions, ≥ 4.5:1 text contrast, and non-color-only status indicators).

| State | Trigger Condition | Required UX Behavior |
| :--- | :--- | :--- |
| **1. Loading** | Initial fetch, pagination, or async job polling | Skeleton loaders matching layout geometry; `aria-busy="true"` without layout shift. |
| **2. Empty** | Valid access, zero records (e.g., no projects, 0 findings, 0 notifications) | Clear explanation, onboarding/action CTA (e.g., `Connect Repository`, `Upload Requirements`), never a blank screen. |
| **3. Error** | Network failure, 5xx API error, or failed scan/upload | Human-readable error message, correlation/request ID for support, `Retry` action; never leak stack traces or secrets. |
| **4. Permission-Denied** | `401`/`403` from backend RBAC, expired `Client Reviewer` invite, or unattested target | Clear "Access Restricted" state explaining required role/scope; back-to-safe-route CTA; never expose hidden resource metadata. |
| **5. Partial-Data** | One analyzer timed out, staging env unreachable, or graph partially parsed | Render completed data clearly alongside an explicit warning banner listing missing/inconclusive components and a re-run CTA. |
| **6. Success** | Data loaded or mutation confirmed | Updated view, accessible toast/live-region confirmation, and clear next-step navigation. |
