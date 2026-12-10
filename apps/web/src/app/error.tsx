"use client";

import { Button } from "@shipproof/ui";

export default function GlobalError({
  error,
  reset,
}: {
  error: Error & { digest?: string };
  reset: () => void;
}) {
  return (
    <main className="mx-auto flex min-h-screen max-w-xl flex-col justify-center gap-4 px-6 py-12">
      <h1 className="text-2xl font-bold text-rose-400">Application Error</h1>
      <p className="text-sm text-slate-300">{error.message || "An unexpected error occurred."}</p>
      <div>
        <Button onClick={reset}>Try Again</Button>
      </div>
    </main>
  );
}
