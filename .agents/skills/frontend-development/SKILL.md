---
name: frontend-development
description: Build Next.js, React, TypeScript, Tailwind, shadcn/ui, and React Flow features following ShipProof standards.
---

# Frontend Development

## 1. Purpose
Implement accessible, type-safe Next.js App Router, Tailwind, `shadcn/ui`, and `@xyflow/react` UI modules.

## 2. Inputs
- Approved `SPEC-XXX`, OpenAPI/Zod contracts, design system tokens.

## 3. Prerequisites
- `SPEC-003` (Monorepo) and `SPEC-013` (Design System) completed.

## 4. Applicable Specifications
- `SPEC-011`–`SPEC-014`, `SPEC-018`, `SPEC-030`–`SPEC-034`, `SPEC-041`–`SPEC-044`

## 5. Workflow
1. Build domain-organized components (100–400 lines; max 999 lines) using `shadcn/ui` and `Zod`.
2. Integrate TanStack Query with typed API clients.
3. Write Vitest + RTL unit tests (explicit dimensions for `@xyflow/react`) and Playwright E2E/axe-core checks.

## 6. Restrictions
- Never enforce authorization solely in frontend code; never expose secrets.

## 7. Expected Outputs
- Type-safe React components, unit tests, and E2E/accessibility tests.

## 8. Verification Requirements
- `pnpm lint`, `pnpm typecheck`, `vitest`, and `playwright` pass.

## 9. Failure Handling
- Report failing type/lint/test outputs verbatim and block merge.
