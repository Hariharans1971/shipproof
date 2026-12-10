import { z } from "zod";

export const ServiceStatusSchema = z.enum(["ok"]);
export type ServiceStatus = z.infer<typeof ServiceStatusSchema>;

export const HealthResponseSchema = z.object({
  status: ServiceStatusSchema,
  service: z.string().min(1),
  version: z.string().min(1),
  environment: z.string().min(1),
});

export type HealthResponse = z.infer<typeof HealthResponseSchema>;
