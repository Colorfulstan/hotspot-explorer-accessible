import { describe, beforeEach, expect, test, vi } from "vitest";
import type { IProverb } from "./useProverbs.ts";

describe("useProverbs", () => {
  beforeEach(() => {
    vi.resetModules();
  });

  test("sorts the proverbs to start with the topmost and end with the lowest coordinates", async () => {
    vi.doMock("../data/proverbs.demo.json", () => ({
      default: [{ y: 5 }, { y: 1 }, { y: 10 }] as Partial<IProverb>[],
    }));
    const { useProverbs } = await import("./useProverbs.ts");
    const { proverbs } = useProverbs();
    expect(proverbs).toEqual([{ y: 1 }, { y: 5 }, { y: 10 }]);
  });
});
