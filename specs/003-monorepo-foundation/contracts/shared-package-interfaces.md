# Contract: Shared Package Interfaces (`packages/*`)

| Package | Exports (`src/index.ts`) | Dependencies | Prohibited Imports |
| :--- | :--- | :--- | :--- |
| `@shipproof/config-typescript` | `base.json`, `nextjs.json`, `react-library.json` | None | Any app code |
| `@shipproof/config-eslint` | `base.mjs`, `nextjs.mjs`, `react-internal.mjs` | `eslint`, `eslint-config-next`, `typescript-eslint` | Any app code |
| `@shipproof/contracts` | `HealthResponseSchema`, `HealthResponse`, `ErrorEnvelopeSchema`, `ErrorEnvelope`, `ServiceStatus` | `zod` | React, DOM, `fetch`, Node-only APIs |
| `@shipproof/api-client` | `createApiClient(config)`, `getHealth(options)`, `ApiClientError` | `@shipproof/contracts` | React, DOM, `apps/*` |
| `@shipproof/ui` | `cn()`, `Button`, `StatusBadge`, `styles.css` | `react`, `lucide-react` (optional), `tailwindcss` | `@shipproof/api-client`, `apps/*` |

## Client Behavior (`@shipproof/api-client`)
- Uses `AbortController` timeout (default `5000ms`, configurable).
- Validates JSON responses with `HealthResponseSchema.safeParse()`.
- On non-2xx, parses `ErrorEnvelopeSchema` if present; on network/timeout/malformed JSON, returns/throws typed `ApiClientError` (`NETWORK_ERROR`, `TIMEOUT_ERROR`, `INVALID_RESPONSE`, `HTTP_ERROR`).
