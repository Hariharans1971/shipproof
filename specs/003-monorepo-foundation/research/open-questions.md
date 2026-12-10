# Open Questions (`SPEC-003` Phase A -> Phase B)

| ID | Question | Options / Context | Impacted Spec | Decision Owner |
| :--- | :--- | :--- | :--- | :--- |
| `OQ-003-01` | Should `SPEC-003` pin `packageManager` to locally installed **`pnpm@10.19.0`** or require upgrading local `pnpm` to **`12.28.0`**? | Staying on `10.19.0` avoids blocking local setup; upgrading aligns with latest major. | `SPEC-003` | Human / Tech Lead |
| `OQ-003-02` | Should `apps/api` source live directly under `apps/api/src/{main.py,core,domains}` or `apps/api/src/shipproof_api/{main.py,core,domains}`? | `SPEC-002` `monorepo-architecture.md` shows `apps/api/src/{main.py,core/,adapters/,domains/}`; Python packaging with `uv` workspaces is cleaner with a named package or `pythonpath = ["src"]`. | `SPEC-003` | Human / Architect |
| `OQ-003-03` | Should `TypeScript` target `7.0.2` (latest) or `5.8.x` if `eslint-config-next` has peer constraints? | Will be tested experimentally in Phase C; pre-authorizing fallback to `5.8.x` avoids Phase C delays. | `SPEC-003` | Human / Tech Lead |
| `OQ-003-04` | Should `packages/contracts` export raw TypeScript (`transpilePackages`) or compiled `dist/` (`tsup`)? | Raw TS (`transpilePackages`) is simpler in `SPEC-003`; compiled `dist/` helps `turbo ^build` caching and non-Next consumers. | `SPEC-003` | Human / Tech Lead |
| `OQ-003-05` | Should `import-linter` be enforced in `SPEC-003` `pnpm lint` or configured in `SPEC-003` and enforced as a blocking gate in `SPEC-005`? | Configuring contract rules in `SPEC-003` and wiring CI gate in `SPEC-005` avoids premature friction while keeping boundaries tested. | `SPEC-003` / `SPEC-005` | Human / Architect |
