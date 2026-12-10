import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import * as apiClient from "@shipproof/api-client";
import { HealthStatusCard } from "../components/health-status-card";

describe("HealthStatusCard", () => {
  it("renders loading state then connected backend state", async () => {
    vi.spyOn(apiClient, "getHealth").mockResolvedValueOnce({
      status: "ok",
      service: "shipproof-api",
      version: "0.1.0",
      environment: "development",
    });

    render(<HealthStatusCard apiBaseUrl="http://127.0.0.1:8000" />);
    expect(screen.getByText(/Connecting to backend service/i)).toBeTruthy();

    await waitFor(() => {
      expect(screen.getByText("Connected")).toBeTruthy();
      expect(screen.getByText("shipproof-api")).toBeTruthy();
    });
  });

  it("renders error state and recovers on retry", async () => {
    const spy = vi
      .spyOn(apiClient, "getHealth")
      .mockRejectedValueOnce(new apiClient.ApiClientError("NETWORK_ERROR", "API down"))
      .mockResolvedValueOnce({
        status: "ok",
        service: "shipproof-api",
        version: "0.1.0",
        environment: "development",
      });

    render(<HealthStatusCard apiBaseUrl="http://127.0.0.1:8000" />);

    await waitFor(() => {
      expect(screen.getByText("Unavailable")).toBeTruthy();
      expect(screen.getByText(/NETWORK_ERROR/)).toBeTruthy();
    });

    fireEvent.click(screen.getByRole("button", { name: /Retry Connection/i }));

    await waitFor(() => {
      expect(screen.getByText("Connected")).toBeTruthy();
    });
    expect(spy).toHaveBeenCalledTimes(2);
  });
});
