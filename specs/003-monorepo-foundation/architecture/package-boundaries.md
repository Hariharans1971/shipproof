# Architecture: Package Boundaries & Dependency Direction

```mermaid
flowchart LR
    Web["apps/web"] --> UI["@shipproof/ui"]
    Web --> Client["@shipproof/api-client"]
    Web --> Contracts["@shipproof/contracts"]
    Client --> Contracts
    Web -.-> TS["@shipproof/config-typescript"]
    Web -.-> ESLint["@shipproof/config-eslint"]
    UI -.-> TS
    UI -.-> ESLint
    Client -.-> TS
    Contracts -.-> TS
```

- **Allowed:** `apps/web` -> `@shipproof/ui`, `@shipproof/api-client`, `@shipproof/contracts`; `@shipproof/api-client` -> `@shipproof/contracts`.
- **Prohibited:** `packages/*` importing from `apps/*`; `@shipproof/contracts` importing React/DOM/fetch; `@shipproof/ui` importing `@shipproof/api-client`; `apps/api` and `apps/worker` cross-importing private internals (`[tool.importlinter]` enforced).
