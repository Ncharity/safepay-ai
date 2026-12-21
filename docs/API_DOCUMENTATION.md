# HTTP API
See /docs on the local FastAPI server. Use JSON, X-SafePay: 1 for writes, and retain the safepay session cookie for saved rows. No image endpoint by design.

- POST /api/analyse with {"text":"Please send your PIN now","save":false}. 3–2,000 characters, including a letter. Returns risk, category, signals (label → reason), guidance (text, source, url, published), optional explanation and nullable id. With save=true the summary is persisted and generation skipped. Never put messages in query strings.
- GET /api/history returns the current browser’s saved summaries newest first, including UTC date, feedback and id.
- PATCH /api/history/{id} with {"feedback":"Helpful"} or {"feedback":"Incorrect"} replaces the rating.
- DELETE /api/history/{id} idempotently removes a matching owned row.

403 missing custom header, 413 missing or oversized write length, 422 invalid fields, 404 inaccessible feedback target. No raw text in validation errors. Cookie isolation is not user authentication.
