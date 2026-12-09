# Individual Functional Requirement Traceability (SPEC-001-FR-001 – 122)

Maps every single one of the 122 approved SPEC-001-FR-* requirements individually to its owning module, architecture component, SPEC-002-AR-*, SPEC-002-AC-*, implementation SPEC-XXX, verification method, and deferred runtime validation.

| FR ID | Module | Architecture Component | Architecture Req | Architecture AC | Implementation Spec(s) | Verification Method | Deferred Runtime Validation |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SPEC-001-FR-001` | `MOD-01` | accounts / AuthProvider | `SPEC-002-AR-006` | `SPEC-002-AC-007` | `SPEC-008`, `SPEC-011` | `Pytest` + `Playwright` | Deferred to `SPEC-008`, `SPEC-011` |
| `SPEC-001-FR-002` | `MOD-02` | workspaces / TenantContext | `SPEC-002-AR-005, AR-007` | `SPEC-002-AC-006` | `SPEC-007`, `SPEC-012` | `Pytest` isolation | Deferred to `SPEC-007`, `SPEC-012` |
| `SPEC-001-FR-003` | `MOD-03` | projects / SSRFValidator | `SPEC-002-AR-011, AR-020` | `SPEC-002-AC-008, AC-013` | `SPEC-014` | `Pytest` + `Playwright` | Deferred to `SPEC-014` |
| `SPEC-001-FR-004` | `MOD-04` | discovery / StaticWorker | `SPEC-002-AR-010, AR-021` | `SPEC-002-AC-010` | `SPEC-017` | `Pytest` fixtures | Deferred to `SPEC-017` |
| `SPEC-001-FR-005` | `MOD-05` | assurance_graph / PG CTEs | `SPEC-002-AR-014, AR-021` | `SPEC-002-AC-009` | `SPEC-018` | `Vitest` + `Playwright` | Deferred to `SPEC-018` |
| `SPEC-001-FR-006` | `MOD-06` | security / StaticWorker | `SPEC-002-AR-010, AR-020` | `SPEC-002-AC-010, AC-013` | `SPEC-026` | `Pytest` SARIF fixtures | Deferred to `SPEC-026` |
| `SPEC-001-FR-007` | `MOD-07` | quality / StaticWorker | `SPEC-002-AR-002, AR-010` | `SPEC-002-AC-004, AC-010` | `SPEC-028` | `Pytest` | Deferred to `SPEC-028` |
| `SPEC-001-FR-008` | `MOD-08` | functional_qa / PlaywrightSandbox | `SPEC-002-AR-010, AR-020` | `SPEC-002-AC-010, AC-013` | `SPEC-029` | `Pytest` + `Playwright` | Deferred to `SPEC-029` |
| `SPEC-001-FR-009` | `MOD-09` | manual_qa / ObjectStorageAdapter | `SPEC-002-AR-009, AR-011` | `SPEC-002-AC-012` | `SPEC-030` | `Playwright` + `Pytest` | Deferred to `SPEC-030` |
| `SPEC-001-FR-010` | `MOD-10` | test_packs / PlaywrightSandbox | `SPEC-002-AR-005, AR-010` | `SPEC-002-AC-010` | `SPEC-037` | `Pytest` + `Vitest` | Deferred to `SPEC-037` |
| `SPEC-001-FR-011` | `MOD-11` | requirements / ai_gateway | `SPEC-002-AR-008, AR-018` | `SPEC-002-AC-011` | `SPEC-021` | `Pytest` injection | Deferred to `SPEC-021` |
| `SPEC-001-FR-012` | `MOD-12` | promise_to_product / Graph | `SPEC-002-AR-021` | `SPEC-002-AC-009` | `SPEC-022` | `Pytest` | Deferred to `SPEC-022` |
| `SPEC-001-FR-013` | `MOD-13` | findings / Policies | `SPEC-002-AR-022` | `SPEC-002-AC-009` | `SPEC-031` | `Pytest` | Deferred to `SPEC-031` |
| `SPEC-001-FR-014` | `MOD-14` | ai_guidance / ai_gateway | `SPEC-002-AR-018, AR-022` | `SPEC-002-AC-011` | `SPEC-032` | `Pytest` mocked AI | Deferred to `SPEC-032` |
| `SPEC-001-FR-015` | `MOD-15` | fix_sandbox / IsolatedBranch | `SPEC-002-AR-020, AR-022` | `SPEC-002-AC-009` | `SPEC-047` | `Pytest` isolation | Deferred to `SPEC-047` |
| `SPEC-001-FR-016` | `MOD-16` | independent_verification | `SPEC-002-AR-022` | `SPEC-002-AC-009` | `SPEC-033` | `Pytest` + `Playwright` | Deferred to `SPEC-033` |
| `SPEC-001-FR-017` | `MOD-17` | change_intelligence / Graph | `SPEC-002-AR-021` | `SPEC-002-AC-009` | `SPEC-038` | `Pytest` | Deferred to `SPEC-038` |
| `SPEC-001-FR-018` | `MOD-18` | readiness / PolicyGate | `SPEC-002-AR-021, AR-022` | `SPEC-002-AC-009` | `SPEC-033` | `Pytest` + `Playwright` | Deferred to `SPEC-033` |
| `SPEC-001-FR-019` | `MOD-19` | passports / ObjectStorageAdapter | `SPEC-002-AR-009, AR-021` | `SPEC-002-AC-009, AC-012` | `SPEC-034` | `Pytest` checksum/PDF | Deferred to `SPEC-034` |
| `SPEC-001-FR-020` | `MOD-20` | acceptance / ClientReviewerRBAC | `SPEC-002-AR-007, AR-009` | `SPEC-002-AC-007, AC-012` | `SPEC-041` | `Playwright` RBAC | Deferred to `SPEC-041` |
| `SPEC-001-FR-021` | `MOD-21` | handover / ObjectStorageAdapter | `SPEC-002-AR-009, AR-019` | `SPEC-002-AC-012` | `SPEC-042` | `Pytest` + `Playwright` | Deferred to `SPEC-042` |
| `SPEC-001-FR-022` | `MOD-22` | experience / axe-core | `SPEC-002-AR-012` | `SPEC-002-AC-016` | `SPEC-043` | `Playwright` + `axe-core` | Deferred to `SPEC-043` |
| `SPEC-001-FR-023` | `MOD-23` | performance / Lighthouse | `SPEC-002-AR-014, AR-020` | `SPEC-002-AC-016` | `SPEC-044` | `Pytest` + `Lighthouse` | Deferred to `SPEC-044` |
| `SPEC-001-FR-024` | `MOD-24` | monitoring / CeleryBeat | `SPEC-002-AR-010, AR-013` | `SPEC-002-AC-010, AC-014` | `SPEC-049` | `Pytest` scheduler | Deferred to `SPEC-049` |
| `SPEC-001-FR-025` | `MOD-25` | cost_intelligence / UsageLedger | `SPEC-002-AR-017` | `SPEC-002-AC-017` | `SPEC-060` | `Pytest` | Deferred to `SPEC-060` |
| `SPEC-001-FR-026` | `MOD-26` | ai_governance / ai_gateway | `SPEC-002-AR-008, AR-018` | `SPEC-002-AC-011` | `SPEC-020` | `Pytest` fail-closed | Deferred to `SPEC-020` |
| `SPEC-001-FR-027` | `MOD-27` | ai_evaluation / ai_gateway | `SPEC-002-AR-018` | `SPEC-002-AC-011` | `SPEC-051` | `Pytest` mocked evals | Deferred to `SPEC-051` |
| `SPEC-001-FR-028` | `MOD-28` | privacy / DataGovernance | `SPEC-002-AR-008, AR-019` | `SPEC-002-AC-011` | `SPEC-052` | `Pytest` fixtures | Deferred to `SPEC-052` |
| `SPEC-001-FR-029` | `MOD-29` | compliance / AssuranceGraph | `SPEC-002-AR-009, AR-021` | `SPEC-002-AC-009` | `SPEC-053` | `Pytest` | Deferred to `SPEC-053` |
| `SPEC-001-FR-030` | `MOD-30` | integrations / ProviderAdapters | `SPEC-002-AR-011, AR-020` | `SPEC-002-AC-008` | `SPEC-015`, `SPEC-016` | `Pytest` adapter | Deferred to `SPEC-015`, `SPEC-016` |
| `SPEC-001-FR-031` | `MOD-31` | reporting / Policies | `SPEC-002-AR-007, AR-011` | `SPEC-002-AC-007, AC-008` | `SPEC-024` | `Pytest` + `Vitest` | Deferred to `SPEC-024` |
| `SPEC-001-FR-032` | `MOD-32` | notifications / EventBus | `SPEC-002-AR-010, AR-013` | `SPEC-002-AC-010, AC-014` | `SPEC-015` | `Pytest` + `Vitest` | Deferred to `SPEC-015` |
| `SPEC-001-FR-033` | `MOD-33` | billing / BillingAdapter | `SPEC-002-AR-017, AR-023` | `SPEC-002-AC-017` | `SPEC-056` | `Pytest` | Deferred to `SPEC-056` |
| `SPEC-001-FR-034` | `MOD-34` | admin / AdminConsole | `SPEC-002-AR-007, AR-013` | `SPEC-002-AC-007, AC-014` | `SPEC-058` | `Pytest` authz | Deferred to `SPEC-058` |
| `SPEC-001-FR-035` | `MOD-35` | enterprise / Policies+SSO | `SPEC-002-AR-005, AR-007, AR-019` | `SPEC-002-AC-006, AC-007` | `SPEC-009` | `Pytest` RBAC | Deferred to `SPEC-009` |
| `SPEC-001-FR-036` | `MOD-01` | accounts / AuthProvider | `SPEC-002-AR-006` | `SPEC-002-AC-007` | `SPEC-008` | `Pytest` + `Playwright` | Deferred to `SPEC-008` |
| `SPEC-001-FR-037` | `MOD-01` | accounts / AuthProvider | `SPEC-002-AR-006` | `SPEC-002-AC-007` | `SPEC-011` | `Pytest` + `Vitest` | Deferred to `SPEC-011` |
| `SPEC-001-FR-038` | `MOD-01` | accounts / AuthProvider | `SPEC-002-AR-006` | `SPEC-002-AC-007` | `SPEC-011` | `Pytest` | Deferred to `SPEC-011` |
| `SPEC-001-FR-039` | `MOD-02` | workspaces / TenantContext | `SPEC-002-AR-005, AR-007` | `SPEC-002-AC-006` | `SPEC-009`, `SPEC-012` | `Pytest` RBAC | Deferred to `SPEC-009`, `SPEC-012` |
| `SPEC-001-FR-040` | `MOD-02` | workspaces / TenantContext | `SPEC-002-AR-005, AR-007` | `SPEC-002-AC-006` | `SPEC-007`, `SPEC-012` | `Pytest` | Deferred to `SPEC-007`, `SPEC-012` |
| `SPEC-001-FR-041` | `MOD-02` | workspaces / TenantContext | `SPEC-002-AR-005, AR-007` | `SPEC-002-AC-006` | `SPEC-009`, `SPEC-012` | `Pytest` | Deferred to `SPEC-009`, `SPEC-012` |
| `SPEC-001-FR-042` | `MOD-03` | projects / SSRFValidator | `SPEC-002-AR-011, AR-020` | `SPEC-002-AC-008, AC-013` | `SPEC-014` | `Pytest` SSRF | Deferred to `SPEC-014` |
| `SPEC-001-FR-043` | `MOD-03` | projects / SSRFValidator | `SPEC-002-AR-011, AR-020` | `SPEC-002-AC-008, AC-013` | `SPEC-014` | `Pytest` | Deferred to `SPEC-014` |
| `SPEC-001-FR-044` | `MOD-03` | projects / SSRFValidator | `SPEC-002-AR-011, AR-020` | `SPEC-002-AC-008, AC-013` | `SPEC-014` | `Vitest` + `Playwright` | Deferred to `SPEC-014` |
| `SPEC-001-FR-045` | `MOD-04` | discovery / StaticWorker | `SPEC-002-AR-010, AR-021` | `SPEC-002-AC-010` | `SPEC-017` | `Pytest` fixtures | Deferred to `SPEC-017` |
| `SPEC-001-FR-046` | `MOD-04` | discovery / StaticWorker | `SPEC-002-AR-010, AR-021` | `SPEC-002-AC-010` | `SPEC-017` | `Pytest` fixtures | Deferred to `SPEC-017` |
| `SPEC-001-FR-047` | `MOD-04` | discovery / StaticWorker | `SPEC-002-AR-010, AR-021` | `SPEC-002-AC-010` | `SPEC-017` | `Pytest` + `Vitest` | Deferred to `SPEC-017` |
| `SPEC-001-FR-048` | `MOD-05` | assurance_graph / PG CTEs | `SPEC-002-AR-014, AR-021` | `SPEC-002-AC-009` | `SPEC-019` | `Pytest` | Deferred to `SPEC-019` |
| `SPEC-001-FR-049` | `MOD-05` | assurance_graph / PG CTEs | `SPEC-002-AR-014, AR-021` | `SPEC-002-AC-009` | `SPEC-036` | `Pytest` | Deferred to `SPEC-036` |
| `SPEC-001-FR-050` | `MOD-05` | assurance_graph / PG CTEs | `SPEC-002-AR-014, AR-021` | `SPEC-002-AC-009` | `SPEC-019` | `Pytest` | Deferred to `SPEC-019` |
| `SPEC-001-FR-051` | `MOD-06` | security / StaticWorker | `SPEC-002-AR-010, AR-020` | `SPEC-002-AC-010, AC-013` | `SPEC-027` | `Pytest` | Deferred to `SPEC-027` |
| `SPEC-001-FR-052` | `MOD-06` | security / StaticWorker | `SPEC-002-AR-010, AR-020` | `SPEC-002-AC-010, AC-013` | `SPEC-026` | `Pytest` | Deferred to `SPEC-026` |
| `SPEC-001-FR-053` | `MOD-06` | security / StaticWorker | `SPEC-002-AR-010, AR-020` | `SPEC-002-AC-010, AC-013` | `SPEC-026`, `SPEC-067` | `Pytest` | Deferred to `SPEC-026`, `SPEC-067` |
| `SPEC-001-FR-054` | `MOD-07` | quality / StaticWorker | `SPEC-002-AR-002, AR-010` | `SPEC-002-AC-004, AC-010` | `SPEC-028` | `Pytest` | Deferred to `SPEC-028` |
| `SPEC-001-FR-055` | `MOD-07` | quality / StaticWorker | `SPEC-002-AR-002, AR-010` | `SPEC-002-AC-004, AC-010` | `SPEC-028` | `Pytest` + `Vitest` | Deferred to `SPEC-028` |
| `SPEC-001-FR-056` | `MOD-08` | functional_qa / PlaywrightSandbox | `SPEC-002-AR-010, AR-020` | `SPEC-002-AC-010, AC-013` | `SPEC-029` | `Pytest` | Deferred to `SPEC-029` |
| `SPEC-001-FR-057` | `MOD-08` | functional_qa / PlaywrightSandbox | `SPEC-002-AR-010, AR-020` | `SPEC-002-AC-010, AC-013` | `SPEC-029` | `Pytest` | Deferred to `SPEC-029` |
| `SPEC-001-FR-058` | `MOD-09` | manual_qa / ObjectStorageAdapter | `SPEC-002-AR-009, AR-011` | `SPEC-002-AC-012` | `SPEC-030` | `Pytest` | Deferred to `SPEC-030` |
| `SPEC-001-FR-059` | `MOD-09` | manual_qa / ObjectStorageAdapter | `SPEC-002-AR-009, AR-011` | `SPEC-002-AC-012` | `SPEC-030` | `Pytest` + `Playwright` | Deferred to `SPEC-030` |
| `SPEC-001-FR-060` | `MOD-10` | test_packs / PlaywrightSandbox | `SPEC-002-AR-005, AR-010` | `SPEC-002-AC-010` | `SPEC-037` | `Pytest` sandbox | Deferred to `SPEC-037` |
| `SPEC-001-FR-061` | `MOD-10` | test_packs / PlaywrightSandbox | `SPEC-002-AR-005, AR-010` | `SPEC-002-AC-010` | `SPEC-037` | `Pytest` isolation | Deferred to `SPEC-037` |
| `SPEC-001-FR-062` | `MOD-11` | requirements / ai_gateway | `SPEC-002-AR-008, AR-018` | `SPEC-002-AC-011` | `SPEC-021` | `Pytest` mocked AI | Deferred to `SPEC-021` |
| `SPEC-001-FR-063` | `MOD-11` | requirements / ai_gateway | `SPEC-002-AR-008, AR-018` | `SPEC-002-AC-011` | `SPEC-021` | `Pytest` | Deferred to `SPEC-021` |
| `SPEC-001-FR-064` | `MOD-11` | requirements / ai_gateway | `SPEC-002-AR-008, AR-018` | `SPEC-002-AC-011` | `SPEC-021`, `SPEC-054` | `Pytest` | Deferred to `SPEC-021`, `SPEC-054` |
| `SPEC-001-FR-065` | `MOD-12` | promise_to_product / Graph | `SPEC-002-AR-021` | `SPEC-002-AC-009` | `SPEC-023` | `Pytest` + `Vitest` | Deferred to `SPEC-023` |
| `SPEC-001-FR-066` | `MOD-12` | promise_to_product / Graph | `SPEC-002-AR-021` | `SPEC-002-AC-009` | `SPEC-023` | `Pytest` | Deferred to `SPEC-023` |
| `SPEC-001-FR-067` | `MOD-12` | promise_to_product / Graph | `SPEC-002-AR-021` | `SPEC-002-AC-009` | `SPEC-023` | `Pytest` | Deferred to `SPEC-023` |
| `SPEC-001-FR-068` | `MOD-13` | findings / Policies | `SPEC-002-AR-022` | `SPEC-002-AC-009` | `SPEC-031` | `Pytest` RBAC | Deferred to `SPEC-031` |
| `SPEC-001-FR-069` | `MOD-13` | findings / Policies | `SPEC-002-AR-022` | `SPEC-002-AC-009` | `SPEC-031`, `SPEC-054` | `Pytest` | Deferred to `SPEC-031`, `SPEC-054` |
| `SPEC-001-FR-070` | `MOD-14` | ai_guidance / ai_gateway | `SPEC-002-AR-018, AR-022` | `SPEC-002-AC-011` | `SPEC-032` | `Pytest` mocked AI | Deferred to `SPEC-032` |
| `SPEC-001-FR-071` | `MOD-14` | ai_guidance / ai_gateway | `SPEC-002-AR-018, AR-022` | `SPEC-002-AC-011` | `SPEC-032` | `Pytest` | Deferred to `SPEC-032` |
| `SPEC-001-FR-072` | `MOD-15` | fix_sandbox / IsolatedBranch | `SPEC-002-AR-020, AR-022` | `SPEC-002-AC-009` | `SPEC-047` | `Pytest` | Deferred to `SPEC-047` |
| `SPEC-001-FR-073` | `MOD-15` | fix_sandbox / IsolatedBranch | `SPEC-002-AR-020, AR-022` | `SPEC-002-AC-009` | `SPEC-047` | `Pytest` | Deferred to `SPEC-047` |
| `SPEC-001-FR-074` | `MOD-15` | fix_sandbox / IsolatedBranch | `SPEC-002-AR-020, AR-022` | `SPEC-002-AC-009` | `SPEC-047` | `Pytest` | Deferred to `SPEC-047` |
| `SPEC-001-FR-075` | `MOD-16` | independent_verification | `SPEC-002-AR-022` | `SPEC-002-AC-009` | `SPEC-039` | `Pytest` | Deferred to `SPEC-039` |
| `SPEC-001-FR-076` | `MOD-16` | independent_verification | `SPEC-002-AR-022` | `SPEC-002-AC-009` | `SPEC-048` | `Pytest` | Deferred to `SPEC-048` |
| `SPEC-001-FR-077` | `MOD-16` | independent_verification | `SPEC-002-AR-022` | `SPEC-002-AC-009` | `SPEC-039` | `Pytest` + `Vitest` | Deferred to `SPEC-039` |
| `SPEC-001-FR-078` | `MOD-17` | change_intelligence / Graph | `SPEC-002-AR-021` | `SPEC-002-AC-009` | `SPEC-038` | `Pytest` | Deferred to `SPEC-038` |
| `SPEC-001-FR-079` | `MOD-17` | change_intelligence / Graph | `SPEC-002-AR-021` | `SPEC-002-AC-009` | `SPEC-038` | `Pytest` | Deferred to `SPEC-038` |
| `SPEC-001-FR-080` | `MOD-18` | readiness / PolicyGate | `SPEC-002-AR-021, AR-022` | `SPEC-002-AC-009` | `SPEC-033`, `SPEC-045` | `Pytest` | Deferred to `SPEC-033`, `SPEC-045` |
| `SPEC-001-FR-081` | `MOD-18` | readiness / PolicyGate | `SPEC-002-AR-021, AR-022` | `SPEC-002-AC-009` | `SPEC-033` | `Vitest` + `Playwright` | Deferred to `SPEC-033` |
| `SPEC-001-FR-082` | `MOD-19` | passports / ObjectStorageAdapter | `SPEC-002-AR-009, AR-021` | `SPEC-002-AC-009, AC-012` | `SPEC-040` | `Pytest` | Deferred to `SPEC-040` |
| `SPEC-001-FR-083` | `MOD-19` | passports / ObjectStorageAdapter | `SPEC-002-AR-009, AR-021` | `SPEC-002-AC-009, AC-012` | `SPEC-034`, `SPEC-040` | `Pytest` | Deferred to `SPEC-034`, `SPEC-040` |
| `SPEC-001-FR-084` | `MOD-19` | passports / ObjectStorageAdapter | `SPEC-002-AR-009, AR-021` | `SPEC-002-AC-009, AC-012` | `SPEC-040` | `Pytest` | Deferred to `SPEC-040` |
| `SPEC-001-FR-085` | `MOD-20` | acceptance / ClientReviewerRBAC | `SPEC-002-AR-007, AR-009` | `SPEC-002-AC-007, AC-012` | `SPEC-041` | `Pytest` + `Playwright` | Deferred to `SPEC-041` |
| `SPEC-001-FR-086` | `MOD-20` | acceptance / ClientReviewerRBAC | `SPEC-002-AR-007, AR-009` | `SPEC-002-AC-007, AC-012` | `SPEC-041` | `Pytest` RBAC | Deferred to `SPEC-041` |
| `SPEC-001-FR-087` | `MOD-20` | acceptance / ClientReviewerRBAC | `SPEC-002-AR-007, AR-009` | `SPEC-002-AC-007, AC-012` | `SPEC-041` | `Pytest` | Deferred to `SPEC-041` |
| `SPEC-001-FR-088` | `MOD-21` | handover / ObjectStorageAdapter | `SPEC-002-AR-009, AR-019` | `SPEC-002-AC-012` | `SPEC-042` | `Pytest` | Deferred to `SPEC-042` |
| `SPEC-001-FR-089` | `MOD-21` | handover / ObjectStorageAdapter | `SPEC-002-AR-009, AR-019` | `SPEC-002-AC-012` | `SPEC-042` | `Pytest` | Deferred to `SPEC-042` |
| `SPEC-001-FR-090` | `MOD-21` | handover / ObjectStorageAdapter | `SPEC-002-AR-009, AR-019` | `SPEC-002-AC-012` | `SPEC-042` | `Pytest` | Deferred to `SPEC-042` |
| `SPEC-001-FR-091` | `MOD-22` | experience / axe-core | `SPEC-002-AR-012` | `SPEC-002-AC-016` | `SPEC-043` | `Playwright` | Deferred to `SPEC-043` |
| `SPEC-001-FR-092` | `MOD-22` | experience / axe-core | `SPEC-002-AR-012` | `SPEC-002-AC-016` | `SPEC-043` | `Pytest` + `Vitest` | Deferred to `SPEC-043` |
| `SPEC-001-FR-093` | `MOD-23` | performance / Lighthouse | `SPEC-002-AR-014, AR-020` | `SPEC-002-AC-016` | `SPEC-044` | `Pytest` | Deferred to `SPEC-044` |
| `SPEC-001-FR-094` | `MOD-23` | performance / Lighthouse | `SPEC-002-AR-014, AR-020` | `SPEC-002-AC-016` | `SPEC-044`, `SPEC-066` | `Pytest` | Deferred to `SPEC-044`, `SPEC-066` |
| `SPEC-001-FR-095` | `MOD-23` | performance / Lighthouse | `SPEC-002-AR-014, AR-020` | `SPEC-002-AC-016` | `SPEC-044` | `Vitest` | Deferred to `SPEC-044` |
| `SPEC-001-FR-096` | `MOD-24` | monitoring / CeleryBeat | `SPEC-002-AR-010, AR-013` | `SPEC-002-AC-010, AC-014` | `SPEC-049` | `Pytest` | Deferred to `SPEC-049` |
| `SPEC-001-FR-097` | `MOD-24` | monitoring / CeleryBeat | `SPEC-002-AR-010, AR-013` | `SPEC-002-AC-010, AC-014` | `SPEC-049` | `Pytest` | Deferred to `SPEC-049` |
| `SPEC-001-FR-098` | `MOD-25` | cost_intelligence / UsageLedger | `SPEC-002-AR-017` | `SPEC-002-AC-017` | `SPEC-060` | `Pytest` | Deferred to `SPEC-060` |
| `SPEC-001-FR-099` | `MOD-25` | cost_intelligence / UsageLedger | `SPEC-002-AR-017` | `SPEC-002-AC-017` | `SPEC-060` | `Pytest` | Deferred to `SPEC-060` |
| `SPEC-001-FR-100` | `MOD-26` | ai_governance / ai_gateway | `SPEC-002-AR-008, AR-018` | `SPEC-002-AC-011` | `SPEC-050` | `Pytest` | Deferred to `SPEC-050` |
| `SPEC-001-FR-101` | `MOD-26` | ai_governance / ai_gateway | `SPEC-002-AR-008, AR-018` | `SPEC-002-AC-011` | `SPEC-050` | `Pytest` | Deferred to `SPEC-050` |
| `SPEC-001-FR-102` | `MOD-26` | ai_governance / ai_gateway | `SPEC-002-AR-008, AR-018` | `SPEC-002-AC-011` | `SPEC-050` | `Pytest` | Deferred to `SPEC-050` |
| `SPEC-001-FR-103` | `MOD-27` | ai_evaluation / ai_gateway | `SPEC-002-AR-018` | `SPEC-002-AC-011` | `SPEC-051` | `Pytest` | Deferred to `SPEC-051` |
| `SPEC-001-FR-104` | `MOD-27` | ai_evaluation / ai_gateway | `SPEC-002-AR-018` | `SPEC-002-AC-011` | `SPEC-051` | `Pytest` | Deferred to `SPEC-051` |
| `SPEC-001-FR-105` | `MOD-28` | privacy / DataGovernance | `SPEC-002-AR-008, AR-019` | `SPEC-002-AC-011` | `SPEC-052` | `Pytest` | Deferred to `SPEC-052` |
| `SPEC-001-FR-106` | `MOD-28` | privacy / DataGovernance | `SPEC-002-AR-008, AR-019` | `SPEC-002-AC-011` | `SPEC-052` | `Pytest` | Deferred to `SPEC-052` |
| `SPEC-001-FR-107` | `MOD-29` | compliance / AssuranceGraph | `SPEC-002-AR-009, AR-021` | `SPEC-002-AC-009` | `SPEC-061` | `Pytest` | Deferred to `SPEC-061` |
| `SPEC-001-FR-108` | `MOD-29` | compliance / AssuranceGraph | `SPEC-002-AR-009, AR-021` | `SPEC-002-AC-009` | `SPEC-053` | `Pytest` | Deferred to `SPEC-053` |
| `SPEC-001-FR-109` | `MOD-30` | integrations / ProviderAdapters | `SPEC-002-AR-011, AR-020` | `SPEC-002-AC-008` | `SPEC-045` | `Pytest` | Deferred to `SPEC-045` |
| `SPEC-001-FR-110` | `MOD-30` | integrations / ProviderAdapters | `SPEC-002-AR-011, AR-020` | `SPEC-002-AC-008` | `SPEC-054` | `Pytest` | Deferred to `SPEC-054` |
| `SPEC-001-FR-111` | `MOD-30` | integrations / ProviderAdapters | `SPEC-002-AR-011, AR-020` | `SPEC-002-AC-008` | `SPEC-016`, `SPEC-054` | `Pytest` | Deferred to `SPEC-016`, `SPEC-054` |
| `SPEC-001-FR-112` | `MOD-31` | reporting / Policies | `SPEC-002-AR-007, AR-011` | `SPEC-002-AC-007, AC-008` | `SPEC-055` | `Pytest` RBAC | Deferred to `SPEC-055` |
| `SPEC-001-FR-113` | `MOD-31` | reporting / Policies | `SPEC-002-AR-007, AR-011` | `SPEC-002-AC-007, AC-008` | `SPEC-055` | `Pytest` | Deferred to `SPEC-055` |
| `SPEC-001-FR-114` | `MOD-32` | notifications / EventBus | `SPEC-002-AR-010, AR-013` | `SPEC-002-AC-010, AC-014` | `SPEC-025` | `Pytest` mock delivery | Deferred to `SPEC-025` |
| `SPEC-001-FR-115` | `MOD-32` | notifications / EventBus | `SPEC-002-AR-010, AR-013` | `SPEC-002-AC-010, AC-014` | `SPEC-025` | `Pytest` | Deferred to `SPEC-025` |
| `SPEC-001-FR-116` | `MOD-33` | billing / BillingAdapter | `SPEC-002-AR-017, AR-023` | `SPEC-002-AC-017` | `SPEC-057` | `Pytest` | Deferred to `SPEC-057` |
| `SPEC-001-FR-117` | `MOD-33` | billing / BillingAdapter | `SPEC-002-AR-017, AR-023` | `SPEC-002-AC-017` | `SPEC-056`, `SPEC-057` | `Pytest` | Deferred to `SPEC-056`, `SPEC-057` |
| `SPEC-001-FR-118` | `MOD-34` | admin / AdminConsole | `SPEC-002-AR-007, AR-013` | `SPEC-002-AC-007, AC-014` | `SPEC-058` | `Pytest` | Deferred to `SPEC-058` |
| `SPEC-001-FR-119` | `MOD-34` | admin / AdminConsole | `SPEC-002-AR-007, AR-013` | `SPEC-002-AC-007, AC-014` | `SPEC-058` | `Pytest` | Deferred to `SPEC-058` |
| `SPEC-001-FR-120` | `MOD-35` | enterprise / Policies+SSO | `SPEC-002-AR-005, AR-007, AR-019` | `SPEC-002-AC-006, AC-007` | `SPEC-059` | `Pytest` | Deferred to `SPEC-059` |
| `SPEC-001-FR-121` | `MOD-35` | enterprise / Policies+SSO | `SPEC-002-AR-005, AR-007, AR-019` | `SPEC-002-AC-006, AC-007` | `SPEC-062`–`SPEC-064` | `Pytest` | Deferred to `SPEC-062`–`SPEC-064` |
| `SPEC-001-FR-122` | `MOD-35` | enterprise / Policies+SSO | `SPEC-002-AR-005, AR-007, AR-019` | `SPEC-002-AC-006, AC-007` | `SPEC-059`, `SPEC-064` | `Pytest` | Deferred to `SPEC-059`, `SPEC-064` |
