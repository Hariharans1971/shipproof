import { describe, expect, it, vi } from "vitest";
import { ApiClientError, getHealth } from "../index";

describe("@shipproof/api-client", () => {
  it("returns validated HealthResponse on 200 OK", async () => {
    const fetchMock = vi.fn().mockResolvedValue(
      new Response(
        JSON.stringify({
          status: "ok",
          service: "shipproof-api",
          version: "0.1.0",
          environment: "development",
        }),
        { status: 200, headers: { "Content-Type": "application/json" } },
      ),
    );
    const res = await getHealth("http://127.0.0.1:8000", { fetchImpl: fetchMock });
    expect(res.status).toBe("ok");
    expect(res.service).toBe("shipproof-api");
  });

  it("throws HTTP_ERROR with parsed ErrorEnvelope on non-2xx", async () => {
    const fetchMock = vi.fn().mockResolvedValue(
      new Response(
        JSON.stringify({
          error: {
            code: "HTTP_503",
            message: "Unavailable",
            correlation_id: "cid-1",
            details: [],
          },
        }),
        { status: 503 },
      ),
    );
    await expect(
      getHealth("http://127.0.0.1:8000", { fetchImpl: fetchMock }),
    ).rejects.toMatchObject({
      code: "HTTP_ERROR",
      status: 503,
      message: "Unavailable",
    });
  });

  it("throws INVALID_RESPONSE on malformed JSON or contract mismatch", async () => {
    const fetchMock = vi.fn().mockResolvedValue(new Response("{bad", { status: 200 }));
    await expect(
      getHealth("http://127.0.0.1:8000", { fetchImpl: fetchMock }),
    ).rejects.toBeInstanceOf(ApiClientError);

    const badSchemaMock = vi
      .fn()
      .mockResolvedValue(new Response(JSON.stringify({ status: "bad" }), { status: 200 }));
    await expect(
      getHealth("http://127.0.0.1:8000", { fetchImpl: badSchemaMock }),
    ).rejects.toMatchObject({ code: "INVALID_RESPONSE" });
  });

  it("throws NETWORK_ERROR when fetch rejects", async () => {
    const fetchMock = vi.fn().mockRejectedValue(new TypeError("Failed to fetch"));
    await expect(
      getHealth("http://127.0.0.1:8000", { fetchImpl: fetchMock }),
    ).rejects.toMatchObject({
      code: "NETWORK_ERROR",
    });
  });

  it("throws TIMEOUT_ERROR when request exceeds timeoutMs", async () => {
    const fetchMock = vi.fn().mockImplementation(
      (_url: string, init?: RequestInit) =>
        new Promise((_resolve, reject) => {
          init?.signal?.addEventListener("abort", () =>
            reject(new DOMException("Aborted", "AbortError")),
          );
        }),
    );
    await expect(
      getHealth("http://127.0.0.1:8000", { timeoutMs: 20, fetchImpl: fetchMock }),
    ).rejects.toMatchObject({ code: "TIMEOUT_ERROR" });
  });
});
