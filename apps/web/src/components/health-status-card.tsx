"use client";

import { useCallback, useEffect, useState } from "react";
import { ApiClientError, getHealth } from "@shipproof/api-client";
import type { HealthResponse } from "@shipproof/contracts";
import { Button, StatusBadge } from "@shipproof/ui";

type HealthState =
  | { kind: "loading" }
  | { kind: "success"; data: HealthResponse }
  | { kind: "error"; message: string; code: string };

export interface HealthStatusCardProps {
  apiBaseUrl: string;
}

export function HealthStatusCard({ apiBaseUrl }: HealthStatusCardProps) {
  const [state, setState] = useState<HealthState>({ kind: "loading" });

  const fetchHealthState = useCallback(async (): Promise<HealthState> => {
    try {
      const data = await getHealth(apiBaseUrl);
      return { kind: "success", data };
    } catch (err) {
      if (err instanceof ApiClientError) {
        return { kind: "error", message: err.message, code: err.code };
      }
      return { kind: "error", message: "Unexpected error", code: "UNKNOWN_ERROR" };
    }
  }, [apiBaseUrl]);

  useEffect(() => {
    let active = true;
    void fetchHealthState().then((nextState) => {
      if (active) {
        setState(nextState);
      }
    });
    return () => {
      active = false;
    };
  }, [fetchHealthState]);

  const handleRetry = useCallback(async () => {
    setState({ kind: "loading" });
    const nextState = await fetchHealthState();
    setState(nextState);
  }, [fetchHealthState]);

  return (
    <section
      aria-label="Backend Health Status"
      aria-busy={state.kind === "loading"}
      className="rounded-lg border border-slate-800 bg-slate-900 p-6 shadow-sm"
    >
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h2 className="text-lg font-semibold text-slate-100">FastAPI Foundation Status</h2>
          <p className="text-sm text-slate-400">Endpoint: {apiBaseUrl}/api/v1/health</p>
        </div>
        {state.kind === "loading" && <StatusBadge label="Checking..." tone="neutral" />}
        {state.kind === "success" && <StatusBadge label="Connected" tone="success" />}
        {state.kind === "error" && <StatusBadge label="Unavailable" tone="error" />}
      </div>

      {state.kind === "loading" && (
        <p className="mt-4 text-sm text-slate-300">Connecting to backend service...</p>
      )}

      {state.kind === "success" && (
        <dl className="mt-4 grid grid-cols-2 gap-3 text-sm sm:grid-cols-4">
          <div>
            <dt className="text-slate-400">Status</dt>
            <dd className="font-mono text-emerald-300">{state.data.status}</dd>
          </div>
          <div>
            <dt className="text-slate-400">Service</dt>
            <dd className="font-mono text-slate-100">{state.data.service}</dd>
          </div>
          <div>
            <dt className="text-slate-400">Version</dt>
            <dd className="font-mono text-slate-100">{state.data.version}</dd>
          </div>
          <div>
            <dt className="text-slate-400">Environment</dt>
            <dd className="font-mono text-slate-100">{state.data.environment}</dd>
          </div>
        </dl>
      )}

      {state.kind === "error" && (
        <div role="alert" className="mt-4 space-y-3">
          <p className="text-sm text-rose-300">
            [{state.code}] {state.message}
          </p>
          <Button onClick={() => void handleRetry()} variant="secondary">
            Retry Connection
          </Button>
        </div>
      )}
    </section>
  );
}
