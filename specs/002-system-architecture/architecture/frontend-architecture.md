# Frontend Architecture (Diagram 4)

**Requirements:** `SPEC-002-AR-001`, `SPEC-002-AR-012`, `SPEC-002-AR-014` | **Coverage:** `13` Public + `22` App Page Categories

```mermaid
flowchart TB
    Next["Next.js App Router (apps/web)"] --> PubGroup["(public) Route Group: 13 Categories (RSC / ISR)"]
    Next --> AuthGroup["(auth) /sign-in, /sign-up, /recover-account, /invite/token"]
    Next --> AppGroup["(app)/w/[slug]/*: Workspace & 22 App Categories"]
    Next --> AdminGroup["(admin)/admin/*: Platform Admin Only"]
    AppGroup --> Shell["Permission-Aware Shell + Tenant Switcher"]
    Shell --> TQ["TanStack Query + packages/api-client (Zod)"]
    Shell --> UI["packages/ui (shadcn/ui + Radix + Tailwind)"]
    Shell --> GraphUI["@xyflow/react Trust Map + Keyboard Table Fallback"]
    Shell --> Forms["React Hook Form + Zod + 6 UI States"]
```

- **Route & Layout Boundaries:** `(public)` uses Server Components for SEO/LCP; `(app)` isolates workspace/project context (`/w/[slug]/projects/[id]/*`); `(admin)` is strictly separated from customer workspaces (`BR-034`).
- **6 Mandatory UI States:** `loading` (`aria-busy`), `empty`, `error` (`correlation_id` + Retry), `permission-denied` (`401`/`403`), `partial-data`, and `success`.
- **Accessibility & i18n:** WCAG 2.1/2.2 AA (`axe-core`), keyboard-accessible table fallback for `@xyflow/react`, responsive viewports, and externalized message bundles (`SPEC-001-NFR-014`). Frontend checks never replace backend RBAC.
