import { z } from "zod";

export const ErrorDetailSchema = z.object({
  field: z.string().optional(),
  message: z.string().min(1),
  type: z.string().optional(),
});

export const ErrorBodySchema = z.object({
  code: z.string().min(1),
  message: z.string().min(1),
  correlation_id: z.string().min(1),
  details: z.array(ErrorDetailSchema).default([]),
});

export const ErrorEnvelopeSchema = z.object({
  error: ErrorBodySchema,
});

export type ErrorDetail = z.infer<typeof ErrorDetailSchema>;
export type ErrorBody = z.infer<typeof ErrorBodySchema>;
export type ErrorEnvelope = z.infer<typeof ErrorEnvelopeSchema>;
