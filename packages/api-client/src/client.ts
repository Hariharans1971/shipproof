import {
  ErrorEnvelopeSchema,
  type HealthResponse,
  HealthResponseSchema,
} from "@shipproof/contracts";
import { ApiClientError } from "./errors";

export interface ApiClientConfig {
  baseUrl: string;
  timeoutMs?: number;
  fetchImpl?: typeof fetch;
}

export interface ApiClient {
  getHealth: (signal?: AbortSignal) => Promise<HealthResponse>;
}

const DEFAULT_TIMEOUT_MS = 5000;

export function createApiClient(config: ApiClientConfig): ApiClient {
  const baseUrl = config.baseUrl.replace(/\/+$/, "");
  const timeoutMs = config.timeoutMs ?? DEFAULT_TIMEOUT_MS;
  const fetchFn = config.fetchImpl ?? fetch;

  async function getHealth(externalSignal?: AbortSignal): Promise<HealthResponse> {
    const controller = new AbortController();
    let timedOut = false;
    const timer = setTimeout(() => {
      timedOut = true;
      controller.abort();
    }, timeoutMs);

    const onExternalAbort = () => controller.abort();
    if (externalSignal) {
      if (externalSignal.aborted) {
        clearTimeout(timer);
        throw new ApiClientError("TIMEOUT_ERROR", "Request aborted");
      }
      externalSignal.addEventListener("abort", onExternalAbort, { once: true });
    }

    try {
      let response: Response;
      try {
        response = await fetchFn(`${baseUrl}/api/v1/health`, {
          method: "GET",
          headers: { Accept: "application/json" },
          signal: controller.signal,
        });
      } catch (err) {
        if (timedOut || controller.signal.aborted) {
          throw new ApiClientError("TIMEOUT_ERROR", "Request timed out", { cause: err });
        }
        throw new ApiClientError("NETWORK_ERROR", "Unable to reach API server", { cause: err });
      }

      let rawJson: unknown;
      try {
        rawJson = await response.json();
      } catch (err) {
        throw new ApiClientError("INVALID_RESPONSE", "API returned malformed JSON", {
          status: response.status,
          cause: err,
        });
      }

      if (!response.ok) {
        const parsedErr = ErrorEnvelopeSchema.safeParse(rawJson);
        if (parsedErr.success) {
          throw new ApiClientError("HTTP_ERROR", parsedErr.data.error.message, {
            status: response.status,
            envelope: parsedErr.data,
          });
        }
        throw new ApiClientError("HTTP_ERROR", `HTTP ${response.status}`, {
          status: response.status,
        });
      }

      const parsed = HealthResponseSchema.safeParse(rawJson);
      if (!parsed.success) {
        throw new ApiClientError("INVALID_RESPONSE", "Health response failed contract validation", {
          status: response.status,
        });
      }
      return parsed.data;
    } finally {
      clearTimeout(timer);
      externalSignal?.removeEventListener("abort", onExternalAbort);
    }
  }

  return { getHealth };
}

export async function getHealth(
  baseUrl: string,
  options?: { timeoutMs?: number; signal?: AbortSignal; fetchImpl?: typeof fetch },
): Promise<HealthResponse> {
  return createApiClient({
    baseUrl,
    timeoutMs: options?.timeoutMs,
    fetchImpl: options?.fetchImpl,
  }).getHealth(options?.signal);
}
