# MOD-32: Notifications

1. **Module ID & Name:** `MOD-32` — Notifications
2. **Business Objective:** Deliver timely, actionable notifications for assessment completions, finding assignments, evidence expiration, client acceptance events, and release gate changes.
3. **Problems Addressed:** Teams missing blocked releases, stale evidence, or client feedback.
4. **Target Personas:** All authenticated B2C and B2B personas.
5. **Scope:** In-app notification center (`v0.1.0`), email & webhook dispatch (`v0.2.0`), user/workspace notification preferences.
6. **Out-of-Scope:** Marketing email campaigns.
7. **Core Features:** `MOD-32-FEAT-001` (In-app notification feed & read state), `MOD-32-FEAT-002` (Email & webhook event dispatcher).
8. **Supporting Features:** `MOD-32-FEAT-003` (Per-event notification preferences).
9. **Stable Feature IDs:** `MOD-32-FEAT-001`–`MOD-32-FEAT-003`.
10. **User Stories:** As a Project Manager, I want immediate notification when a Client Reviewer submits feedback or a release gate flips to `Not ready`.
11. **Functional Requirements:** `SPEC-001-FR-032` — System shall dispatch tenant-scoped notifications asynchronously, honor user preferences, and redact sensitive details from external emails/webhooks.
12. **Non-Functional Requirements:** `SPEC-001-NFR-002` (Delivery reliability), `SPEC-001-NFR-007` (Privacy).
13. **Business Rules:** `BR-032` (External email/webhook notifications must never include raw source code, secrets, or unauthenticated presigned artifact URLs).
14. **Required Inputs:** Domain event, recipient list, channel preferences.
15. **Expected Outputs:** In-app notification item, dispatched email/webhook, delivery audit log.
16. **User Workflows:** Domain event fires → Worker evaluates preferences → Dispatch in-app/email/webhook → User marks read.
17. **Conceptual Data Entities:** `NotificationItem`, `NotificationPreference`, `DeliveryLog`.
18. **Roles & Permissions:** Users manage own preferences; `Admin` configures workspace webhook endpoints.
19. **Dependencies:** `SPEC-015`, `SPEC-025`.
20. **Failure & Recovery States:** Webhook/email bounce → retry with backoff, log failed delivery.
21. **Security Requirements:** Sign outgoing webhooks (HMAC); validate recipient membership before sending.
22. **Privacy Requirements:** Minimize sensitive data in email subjects/bodies.
23. **Accessibility Requirements:** Accessible notification popover and ARIA live updates.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD32-01` — Gate failure creates an in-app notification and dispatches signed webhook without leaking secrets.
25. **Verification Methods:** `Pytest` mocked email/webhook delivery tests.
26. **Success Metrics:** Notification delivery latency (< 30s target, provisional).
27. **Implementation Spec Mapping:** `SPEC-015` (Base), `SPEC-025` (Webhooks/Email).
28. **Release Mapping:** `v0.1.0` (Base), `v0.2.0` (Full).
29. **Classification:** **MVP**.
30. **Open Questions:** Email provider adapter selection (`SPEC-025`).
