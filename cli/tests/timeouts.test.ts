/**
 * How long a command waits before it gives up on the API.
 *
 * Without `--timeout`, `lookup` and its `parse` alias wait the SDK's 190-second
 * lookup default, because an on-demand lookup can take up to 180 seconds.
 * Every other command waits the SDK's 30-second default.
 */

import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

import { afterEach, describe, expect, it, vi } from "vitest";

import { run } from "../src/run.js";
import { TEST_KEY } from "./harness.js";

const PRODUCT_URL = "https://example.com/products/linen-dress";

afterEach(() => {
  vi.useRealTimers();
});

/**
 * Run the CLI against an API that never answers, and assert the request is
 * aborted after exactly `ms`: still waiting at `ms - 1`, aborted at `ms`.
 */
async function expectAbortAfter(ms: number, argv: readonly string[]): Promise<void> {
  vi.useFakeTimers({ toFake: ["setTimeout", "clearTimeout"] });
  const cacheDir = mkdtempSync(join(tmpdir(), "octogen-cli-timeout-"));
  let aborted = false;
  const fetchImpl: typeof globalThis.fetch = (_input, init) =>
    new Promise((_resolve, reject) => {
      init?.signal?.addEventListener("abort", () => {
        aborted = true;
        reject(new Error("The operation was aborted"));
      });
    });

  try {
    const exit = run({
      argv: [...argv, "--no-retry"],
      cwd: cacheDir,
      env: { OCTOGEN_CACHE_DIR: cacheDir, OCTOGEN_PLATFORM_API_KEY: TEST_KEY },
      fetch: fetchImpl,
      isTty: false,
      random: () => 0.5,
      readStdin: () => "",
      sleep: () => Promise.resolve(),
      stderr: () => undefined,
      stdout: () => undefined,
    });

    await vi.advanceTimersByTimeAsync(ms - 1);
    expect(aborted).toBe(false);
    await vi.advanceTimersByTimeAsync(1);
    expect(aborted).toBe(true);
    expect(await exit).not.toBe(0);
  } finally {
    rmSync(cacheDir, { force: true, recursive: true });
  }
}

describe("request timeouts", () => {
  it("waits 190 seconds for lookup and parse without --timeout", async () => {
    await expectAbortAfter(190_000, ["lookup", PRODUCT_URL]);
    await expectAbortAfter(190_000, ["parse", PRODUCT_URL]);
  });

  it("waits 30 seconds for search without --timeout", async () => {
    await expectAbortAfter(30_000, ["search", "linen dress"]);
  });

  it("uses --timeout for lookup and search alike", async () => {
    await expectAbortAfter(5_000, ["lookup", PRODUCT_URL, "--timeout", "5"]);
    await expectAbortAfter(5_000, ["search", "linen dress", "--timeout", "5"]);
  });
});
