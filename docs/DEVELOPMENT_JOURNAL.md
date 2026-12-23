# Development journal · 21 December 2026

Plan: verify primary guidance and data rights; train a reproducible spam proxy; validate a FastAPI + React text flow; add local OCR and constrained explanations; test, capture and prepare publication.

The workspace started empty. UCI's licence allows attributed reuse but the labels do not support fraud probabilities. Use a separate synthetic challenge set and explicit risk policy. Found a local Ollama service, so no external AI credentials are needed. ZICTA pages initially returned only an app shell; check rendered content before citing.

The UCI-only model missed seven of eight fictional threats. Added 28 independently worded training examples after inspecting development errors. The hybrid now catches four; the separate policy added a contact-change warning after a new-line story passed as low. This is development feedback, not fresh validation.

Built the FastAPI text route and React checker and exercised a prize example before adding constrained local generation. Tesseract runs in the browser so there is no screenshot retention path on the server. The first Vitest fork pool and Uvicorn reload process encountered Windows sandbox restrictions; a threaded test pool and single-process server worked. The tokenizer major version changed its API, so the optional MiniLM comparison pins a compatible release. MiniLM improved held-out spam recall at the cost of more false positives.

Verified rendered ZICTA dashboard and device-security content in Edge. Ran training, policy audit, 7 backend tests, 4 frontend tests, production build and browser checks including local Qwen and OCR. Saved desktop/mobile/results screenshots. Repository publication not verified.

## 23 December 2026 · Version 1.0.0

Reviewed the release tree, separated the original task instructions from the public scope document and checked the dataset citation against UCI. Reinstalled dependencies in an isolated copy, reproduced the sparse reports and triage audit, and reran the optional MiniLM comparison. All four JSON reports matched their recorded values. The default classifier, thresholds, safety checks and local-only AI design are unchanged.

Updated the API version and prototype notice. Corrected the analytics label for one saved result. Ran all 11 automated tests and a production-build browser check with a temporary Edge profile. Captured six screens using only fictional content. The local Qwen summary appeared and the English screenshot fixture was correctly transcribed. The Git history scan found no detected secrets. No claims about field accuracy or user outcomes follow from these checks.
