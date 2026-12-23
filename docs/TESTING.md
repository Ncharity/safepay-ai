# Verification
Use the root environment described in the [README](../README.md).

```powershell
.venv/Scripts/python -m backend.train
.venv/Scripts/python -m backend.audit
.venv/Scripts/python -m pytest -q
npm --prefix frontend test
npm --prefix frontend run build
```

Optional comparison on x86-64 CPU with AVX2:

```powershell
.venv/Scripts/python -m pip install -r comparison.txt
.venv/Scripts/python -m backend.compare
```

The comparator fetches a pinned Apache-2.0 [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41) quantised ONNX graph and tokenizer and verifies both hashes. It writes a report without changing the deployed classifier. Small numeric differences are possible across CPUs.

**Local run, 23 December 2026:** 7 Pytest and 4 Vitest tests passed; TypeScript and Vite production build passed. Tests cover validation, masking, risk handling, negation, combined instructions, ownership, deletion, feedback, fallback, rejected model output, image signatures and aggregation. Tests use in-memory SQLite. The [CI workflow](../.github/workflows/checks.yml) runs the core checks without Ollama. Browser and transformer runs are separate local checks.

With Microsoft Edge installed and the built app running at http://127.0.0.1:8100, run `.venv/Scripts/python smoke.py`. This Playwright script uses an isolated profile, rewrites the six documentation screenshots, rates and deletes a fictional summary, checks charts, tests 390 px layout overflow and checks OCR on a generated message image. The built app passed with a local Qwen summary and correctly extracted the English fixture. This single screenshot is not an OCR quality benchmark.
