# Frontend Foundation (`apps/web`)

- **References:** `SPEC-002` [frontend-architecture.md](../../002-system-architecture/architecture/frontend-architecture.md), `frontend-development` skill.

## 1. Stack & Structure (`apps/web`)

- **Framework:** Next.js `16.5.1` (App Router, `src/app/`).
- **UI & Styling:** React `19.3.1`, TypeScript (strict), Tailwind CSS `4.3.5` (`@tailwindcss/postcss`, CSS-first `@theme`), `lucide-react` `1.89.0`, consuming `@shipproof/ui` (`packages/ui`).
- **Directory Layout (`SPEC-003` minimal):**
  ```text
  apps/web/
  ├── package.json
  ├── next.config.ts          # transpilePackages: ["@shipproof/ui", "@shipproof/contracts", "@shipproof/api-client"]
  ├── tsconfig.json           # extends @shipproof/config-typescript/nextjs.json
  ├── eslint.config.mjs       # extends @shipproof/config-eslint/nextjs
  ├── postcss.config.mjs      # @tailwindcss/postcss
  └── src/
      ├── app/
      │   ├── layout.tsx
      │   ├── globals.css     # @import "tailwindcss"; + @shipproof/ui theme
      │   └── page.tsx        # Minimal walking-skeleton landing + API health status check
      ├── lib/
      │   └── env.ts          # Zod-validated NEXT_PUBLIC_API_URL
      └── __tests__/
          └── page.test.tsx   # Vitest + RTL unit test
  ```

## 2. Constraints & Exclusions

- **No auth/tenancy/design-system bloat in `SPEC-003`:** `(auth)`, `(app)/w/[slug]/*`, `(admin)`, `@clerk/nextjs`, `@xyflow/react`, and full 13+22 page categories belong to `SPEC-008`, `SPEC-013`, `SPEC-014`, `SPEC-018`.
- **Line Ceiling:** All files `<= 999` lines (target `100`–`400`).
