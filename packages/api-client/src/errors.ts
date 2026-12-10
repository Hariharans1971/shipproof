import { type ErrorEnvelope, ErrorEnvelopeSchema } from "@shipproof/contracts";

export type ApiClientErrorCode =
  "NETWORK_ERROR" | "TIMEOUT_ERROR" | "INVALID_RESPONSE" | "HTTP_ERROR";

export class ApiClientError extends Error {
  readonly code: ApiClientErrorCode;
  readonly status?: number;
  readonly envelope?: ErrorEnvelope;

  constructor(
    code: ApiClientErrorCode,
    message: string,
    options?: { status?: number; envelope?: ErrorEnvelope; cause?: unknown },
  ) {
    super(message, { cause: options?.cause });
    this.name = "ApiClientError";
    this.code = code;
    this.status = options?.status;
    this.envelope = options?.envelope;
  }
}

export { ErrorEnvelopeSchema };
