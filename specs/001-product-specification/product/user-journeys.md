# SPEC-001: End-to-End User Journeys & Alternate Paths

## 1. Core 19-Step Happy-Path Journey (Agency / Startup Release)
1. Create account (`MOD-01`) → 2. Create/join workspace (`MOD-02`) → 3. Create project (`MOD-03`) → 4. Connect authorized repository (`MOD-30`) → 5. Register approved staging environment with ownership attestation (`MOD-03`) → 6. Upload/define requirements (`MOD-11`) → 7. Discover components (`MOD-04`) → 8. Construct Assurance Graph (`MOD-05`) → 9. Map requirements to evidence (`MOD-12`) → 10. Run authorized functional QA (`MOD-08`), manual QA (`MOD-09`), and defensive checks (`MOD-06`, `MOD-07`) → 11. Identify missing features & Unified Findings (`MOD-12`, `MOD-13`) → 12. Review AI remediation guidance (`MOD-14`) → 13. Obtain human approval for proposed changes (`MOD-15`) → 14. Independently verify approved changes (`MOD-16`) → 15. Evaluate release readiness (`MOD-18`) → 16. Generate version-specific Evidence Passport (`MOD-19`) → 17. Invite `Client Reviewer` for acceptance (`MOD-20`) → 18. Complete ownership & handover checklist (`MOD-21`) → 19. Enable continuous monitoring (`MOD-24`).

## 2. Mandatory Alternate & Failure Workflows
- **Incomplete Requirements:** Project runs discovery + defensive checks without SOW; Promise-to-Product marks requirements `Untested`/`Missing` and readiness returns `Insufficient evidence`.
- **Failed Integration (GitHub/Linear):** Show `Error` state with token-reauth CTA; allow manual archive/Markdown upload fallback.
- **Unavailable Staging Environment:** Functional QA (`MOD-08`) marks run `Inconclusive`; static discovery/security (`MOD-04`, `MOD-06`, `MOD-07`) still completes in `partial-data` mode.
- **Expired Target Authorization or Guest Invite:** Active QA and `Client Reviewer` access fail closed (`403` / `permission-denied`) with audit log and renewal workflow.
- **Inconclusive Evidence:** Readiness gate (`MOD-18`) blocks `Ready` verdict and surfaces exact inconclusive items.
