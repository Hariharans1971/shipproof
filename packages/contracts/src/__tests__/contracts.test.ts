import { describe, expect, it } from "vitest";
import { ErrorEnvelopeSchema, HealthResponseSchema } from "../index";

describe("@shipproof/contracts", () => {
  it("validates a valid HealthResponse payload", () => {
    const parsed = HealthResponseSchema.safeParse({
      status: "ok",
      service: "shipproof-api",
      version: "0.1.0",
      environment: "development",
    });
    expect(parsed.success).toBe(true);
  });

  it("rejects invalid status values in HealthResponseSchema", () => {
    const parsed = HealthResponseSchema.safeParse({
      status: "degraded",
      service: "shipproof-api",
      version: "0.1.0",
      environment: "development",
    });
    expect(parsed.success).toBe(false);
  });

  it("validates a standard ErrorEnvelope payload", () => {
    const parsed = ErrorEnvelopeSchema.safeParse({
      error: {
        code: "VALIDATION_ERROR",
        message: "Invalid request",
        correlation_id: "corr-123",
        details: [{ field: "name", message: "Required" }],
      },
    });
    expect(parsed.success).toBe(true);
  });

  it("rejects ErrorEnvelope without correlation_id", () => {
    const parsed = ErrorEnvelopeSchema.safeParse({
      error: {
        code: "INTERNAL_ERROR",
        message: "Failed",
      },
    });
    expect(parsed.success).toBe(false);
  });

  it("verifies live FastAPI OpenAPI sample parity when PARITY_HEALTH_JSON is provided", () => {
    const rawHealth = process.env.PARITY_HEALTH_JSON;
    const rawError = process.env.PARITY_ERROR_JSON;
    if (rawHealth && rawError) {
      expect(HealthResponseSchema.safeParse(JSON.parse(rawHealth)).success).toBe(true);
      expect(ErrorEnvelopeSchema.safeParse(JSON.parse(rawError)).success).toBe(true);
    }
  });
});
