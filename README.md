# SafePay AI
**Think Before You Transact.** An independent, Zambia-focused mobile money safety checker. Paste a message or review text read from a screenshot, then see possible risks and practical verification steps. No payment integrations or paid AI keys.

![SafePay checker](docs/checker.png)

[Mobile view](docs/mobile.png) · [Example assessment](docs/result.png) · [Model evaluation](docs/MODEL_EVALUATION.md) · [Case study](docs/CASE_STUDY.md)

## Run locally
Use Python 3.12, Node 22.18+ and npm. From the repository root in PowerShell:

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m backend.train
npm --prefix frontend ci
npm --prefix frontend run build
.venv/Scripts/python -m uvicorn backend.main:app --host 127.0.0.1 --port 8100 --no-access-log
```

On Linux/macOS substitute .venv/bin/python. First setup requires internet for dependencies and the checksum-pinned UCI archive. Open http://127.0.0.1:8100 and select **Fake prize** → **Analyse message**. The three examples are fictional. Never submit real codes, passwords, names or financial details. For hot reload, run `npm --prefix frontend run dev` separately; Vite proxies /api to port 8100.

**Optional local summary:** install [Ollama](https://ollama.com), start its local service, and run `ollama pull qwen2.5:0.5b`. The server calls only loopback and sends only model-derived labels and reviewed clauses. Qwen selects an extractive explanation under a JSON constraint. When unavailable, the normal risk, signs and citations still work. Set SAFEPAY_LLM=0 to disable. No model is downloaded by the analysis endpoint.

## What the results mean
The classifier learns **spam vs ordinary SMS**, not confirmed fraud. The hybrid detected 86/93 UCI test spam texts but just 4/8 fictional Zambia-specific threats. Separate safety rules can escalate risk. Neither these rules nor a low rating certify a sender. No provider, bank or regulator endorses this project.

## Project guide
- [Brief](docs/PROJECT_BRIEF.md) · [Research](docs/PROBLEM_RESEARCH.md) · [Data & attribution](docs/DATASET_DOCUMENTATION.md)
- [Architecture](docs/ARCHITECTURE.md) · [API](docs/API_DOCUMENTATION.md) · [Model card](docs/AI_MODEL_CARD.md)
- [Tests and reproduction](docs/TESTING.md) · [Deployment](docs/DEPLOYMENT.md)
- [Journal](docs/DEVELOPMENT_JOURNAL.md) · [Learning notes](docs/LEARNING_NOTES.md) · [Changelog](CHANGELOG.md)
