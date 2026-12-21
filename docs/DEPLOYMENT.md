# Deployment boundaries

The [README](../README.md) runs the compiled UI and API from one loopback origin. Build before starting FastAPI. Train from source on the target machine with pinned dependencies; restart after replacing the model. Never load third-party pickle/joblib files. Initial installation needs network access; routine analysis and OCR work locally. Set SAFEPAY_LLM=0 to disable Ollama. The optional SAFEPAY_DB SQLAlchemy URL defaults to SQLite in the working directory.

**Before public hosting:** use a dedicated origin, TLS, strict allowed hosts and origin checks, body limits, rate limiting, bounded OCR/LLM resources and a retention/deletion policy. Keep prompts, request bodies and session cookies out of logs and tracing. Do not expose Ollama or the Vite dev server. Review data protection obligations, localise source guidance, independently validate the model, and establish authentication before shared accounts. SQLite is for the demo; production PostgreSQL would require a driver, migrations, access controls and tested backups.

Publishing the code is different from hosting a service. Exclude datasets, runtime models, SQLite files, local environments and secrets. Only fictional examples and aggregate reports belong in Git. GitHub Actions verifies the core without an LLM; it does not deploy the application.
