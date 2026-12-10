import { HealthStatusCard } from "../components/health-status-card";
import { getPublicEnv } from "../lib/env";

export default function HomePage() {
  const env = getPublicEnv();

  return (
    <main className="mx-auto flex min-h-screen max-w-3xl flex-col justify-center gap-6 px-6 py-12">
      <header className="space-y-2">
        <p className="text-xs font-semibold uppercase tracking-widest text-blue-400">
          ShipProof Foundation
        </p>
        <h1 className="text-3xl font-bold tracking-tight text-slate-50">
          Monorepo Walking Skeleton
        </h1>
        <p className="text-sm text-slate-400">
          Build with any AI. Verify independently. Ship with evidence.
        </p>
      </header>
      <HealthStatusCard apiBaseUrl={env.NEXT_PUBLIC_API_URL} />
    </main>
  );
}
