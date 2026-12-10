# SPEC-003 Phase C: Frontend Architecture Audit (`FIND-003-10`)

- **Scope:** Minimal `apps/web` Next.js `16.5.1` App Router shell + `@shipproof/ui` + `@shipproof/api-client` + `@shipproof/contracts`. (Excludes `SPEC-013`/`014`.)
- **Findings & Reconciliations:**
  1. **Server/Client Boundary:** `layout.tsx` and `page.tsx` shell remain Server Components; interactive health-check status + Retry panel is a dedicated `'use client'` component (`HealthStatusCard`) so `next build` succeeds **without** requiring a live backend at build time.
  2. **Missing DevDependencies (`FIND-003-10`):** `apps/web` and `packages/ui` must explicitly declare `@types/react`, `@types/react-dom`, `@types/node`, `jsdom`, and `@vitejs/plugin-react` for `tsc --noEmit` and `vitest` React 19 execution.
  3. **Tailwind v4 Workspace Scanning (`FIND-003-10`, `C1-05`):** `apps/web/src/app/globals.css` must include `@source "../../../../packages/ui/src";` (four `..` levels from `apps/web/src/app/` to repo root) alongside `@import "tailwindcss";` so Tailwind v4 discovers utility classes inside `@shipproof/ui`, verified by a production `next build` CSS output check.
  4. **Env Validation:** `NEXT_PUBLIC_API_URL` is validated at runtime via Zod with safe fallback/clear error state; no server-only secrets are prefixed with `NEXT_PUBLIC_`.
  5. **Accessibility & UI States:** Semantic `<main>`, `<h1>`, `aria-busy="true"` on `loading`, clear `success` badge, and keyboard-focusable Retry button on `error`.
