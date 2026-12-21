import { test, expect } from "vitest";
import { counts, validate } from "./lib";
import { extract } from "./ocr";
test("rejects invalid input", () => {
  for (const s of [" ", "123", "@!", "x".repeat(2001)])
    expect(validate(s)).toBe(false);
  expect(validate("Send K50")).toBe(true);
});
test("groups saved summaries", () =>
  expect(counts(["a", "b", "a"])[0]?.value).toBe(2));
test("rejects disguised images", async () => {
  await expect(
    extract(new File(["hello"], "bad.png", { type: "image/png" })),
  ).rejects.toThrow("Invalid image");
});
import { redact } from "./lib";
test("masks sensitive data before sending", () =>
  expect(redact("PIN 8123 jane@example.org https://example.org")).toBe(
    "PIN 0000 emailaddress weblink",
  ));
