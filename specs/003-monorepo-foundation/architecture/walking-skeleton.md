# Architecture: Walking Skeleton Flow (`SPEC-003`)

```mermaid
sequenceDiagram
    participant Dev as Developer / Browser
    participant Web as apps/web (Next.js :3000)
    participant Client as @shipproof/api-client
    participant API as apps/api (FastAPI :8000)
    participant Worker as apps/worker (Smoke CLI)

    Dev->>API: Boot uvicorn shipproof_api.main:app
    Dev->>Web: Open http://127.0.0.1:3000
    Web->>Client: getHealth(NEXT_PUBLIC_API_URL)
    Client->>API: GET /api/v1/health
    API-->>Client: 200 OK + X-Correlation-ID + HealthResponse JSON
    Client-->>Web: Zod-validated HealthResponse (status: ok)
    Web-->>Dev: Render Success StatusBadge
    Dev->>API: Stop API
    Web->>Client: Retry getHealth()
    Client-->>Web: Typed ApiClientError (NETWORK_ERROR)
    Web-->>Dev: Render Error state + Retry button
    Dev->>Worker: Run shipproof-worker-smoke
    Worker-->>Dev: Structured JSON worker_status()
```
