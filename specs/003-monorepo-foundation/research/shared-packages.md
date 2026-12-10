# Shared Packages Design (`packages/*`)

- **References:** `SPEC-002` [monorepo-architecture.md](../../002-system-architecture/architecture/monorepo-architecture.md).

| Package | Package Name | Purpose in `SPEC-003` | Exports / Strategy | Downstream Growth |
| :--- | :--- | :--- | :--- | :--- |
| `packages/config-typescript` | `@shipproof/config-typescript` | Shared `base.json`, `nextjs.json`, `react-library.json` (`strict: true`, `noUncheckedIndexedAccess: true`) | JSON tsconfig presets | All TS apps & packages extend these |
| `packages/config-eslint` | `@shipproof/config-eslint` | Shared ESLint flat config (`base.mjs`, `nextjs.mjs`, `react-internal.mjs`) | ESM flat config exports | Adds stricter accessibility/import rules in `SPEC-005`/`013` |
| `packages/contracts` | `@shipproof/contracts` | Shared Zod schemas, API health contract, standard error envelope types, shared enums | Explicit `src/index.ts` barrel + `tsup` or TS source export | Expands with domain enums/error codes (`SPEC-006`+) |
| `packages/api-client` | `@shipproof/api-client` | Typed `fetch` wrapper + health endpoint client validated with `@shipproof/contracts` Zod schemas | Explicit `src/index.ts` | OpenAPI-generated client added in `SPEC-005`/`011` (`openapi-typescript` / `orval`) |
| `packages/ui` | `@shipproof/ui` | Minimal `shadcn/ui` + Tailwind v4 `@theme` base, `cn()` utility, and 1–2 foundational primitives (`Button`, `StatusBadge`) | `src/index.ts` + `styles.css` | Full design system & 6 UI states in `SPEC-013` |

## Key Boundaries
- `packages/ui` never imports `apps/web` or backend logic.
- `packages/contracts` has zero runtime side effects (pure Zod schemas/types).
- `packages/api-client` depends only on `@shipproof/contracts` (no React/DOM coupling so it works in Server Components and tests).
