import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { Button, StatusBadge, cn } from "../index";

describe("@shipproof/ui", () => {
  it("combines truthy class names with cn()", () => {
    expect(cn("a", false, null, undefined, "b")).toBe("a b");
  });

  it("renders accessible Button and StatusBadge", () => {
    render(
      <div>
        <Button>Retry</Button>
        <StatusBadge label="Connected" tone="success" />
      </div>,
    );
    expect(screen.getByRole("button", { name: "Retry" })).toBeTruthy();
    expect(screen.getByText("Connected")).toBeTruthy();
  });
});
