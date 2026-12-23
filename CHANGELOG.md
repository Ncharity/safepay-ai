# Changelog

## [1.0.0](https://github.com/Ncharity/safepay-ai/releases/tag/v1.0.0) · 2026-12-23

First official release of SafePay AI, an independent educational AI prototype for mobile money users in Zambia. **Not a validated financial fraud detection service.**

### Included
- English message analysis with a supervised word and character TF-IDF classifier, explicit safety checks, four risk levels and cited prevention guidance.
- In-browser screenshot OCR with editable text before submission. The image is not uploaded.
- Optional extractive summaries via local Qwen, with a deterministic fallback when generation is unavailable or invalid.
- Optional browser-scoped summaries, feedback, deletion, analytics and a fraud awareness centre.
- Reproducible model training, a MiniLM comparison, a fictional Zambia-focused audit, automated checks, screenshots and technical documentation.

### Evidence and limits
The classifier missed 7 of 93 spam messages in the UCI test split and 4 of 8 suspicious messages in the fictional local development set. These are different tasks. Neither measures real-world fraud prevention. See the [evaluation](docs/MODEL_EVALUATION.md).

The application cannot verify transactions, authenticate senders or stop payments. No cloud AI credentials are needed. The release contains source code, not private histories, training archives or model binaries.
