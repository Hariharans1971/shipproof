import { cn } from "../lib/utils";

export type BadgeTone = "neutral" | "success" | "error";

export interface StatusBadgeProps {
  label: string;
  tone?: BadgeTone;
  className?: string;
}

const TONE_CLASSES: Record<BadgeTone, string> = {
  neutral: "border-slate-700 bg-slate-800 text-slate-200",
  success: "border-emerald-700 bg-emerald-950 text-emerald-300",
  error: "border-rose-700 bg-rose-950 text-rose-300",
};

export function StatusBadge({ label, tone = "neutral", className }: StatusBadgeProps) {
  return (
    <span
      className={cn(
        "inline-flex items-center rounded-full border px-3 py-1 text-xs font-semibold uppercase tracking-wide",
        TONE_CLASSES[tone],
        className,
      )}
    >
      {label}
    </span>
  );
}
