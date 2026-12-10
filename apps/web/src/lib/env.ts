import { z } from "zod";

const PublicEnvSchema = z.object({
  NEXT_PUBLIC_API_URL: z.string().url().default("http://127.0.0.1:8000"),
});

export function getPublicEnv() {
  const rawUrl = process.env.NEXT_PUBLIC_API_URL;
  return PublicEnvSchema.parse({
    NEXT_PUBLIC_API_URL: rawUrl && rawUrl.trim().length > 0 ? rawUrl : undefined,
  });
}
