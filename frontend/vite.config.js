import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwind from "@tailwindcss/vite";
import { copyFileSync, mkdirSync } from "node:fs";
mkdirSync("public/ocr", { recursive: true });
for (const [from, to] of [
  ["tesseract.js/dist/worker.min.js", "worker.js"],
  ["tesseract.js-core/tesseract-core-lstm.wasm.js", "core.js"],
  [
    "@tesseract.js-data/eng/4.0.0_best_int/eng.traineddata.gz",
    "eng.traineddata.gz",
  ],
])
  copyFileSync("node_modules/" + from, "public/ocr/" + to);
export default defineConfig({
  plugins: [react(), tailwind()],
  server: { proxy: { "/api": "http://127.0.0.1:8100" } },
});
