# SafePay AI

**Think Before You Transact.** A mobile money scam awareness tool designed for Zambia.

[Version 1.0.0](https://github.com/Ncharity/safepay-ai/releases/tag/v1.0.0) · [Installation](#run-locally) · [Evaluation](docs/MODEL_EVALUATION.md) · [Case study](docs/CASE_STUDY.md)

> **Independent educational AI prototype.** SafePay AI is not a validated financial fraud detection service. It cannot verify a sender, check a balance, reverse a transfer or certify a message as safe. It is not affiliated with any bank, mobile network operator or regulator.

![SafePay AI checker with text and screenshot tabs and three fictional examples](docs/checker.png)

## Why build this?

A message says someone sent money to your wallet by mistake. It asks you to return the funds to another number. The message itself cannot prove a deposit happened. SafePay highlights the reversal request and the change of number, explains why they matter and suggests checks to make before acting.

The [research notes](docs/PROBLEM_RESEARCH.md) explain why SMS and chat screenshots are both in scope, and why complaint counts are not national fraud rates.

## Try it

1. Choose **Fake prize**, **Account alert** or **Wrong transfer** for a fictional example. Alternatively, paste English text or choose **Upload screenshot**. Review and correct the extracted words.
2. Remove names, passwords, PINs, one-time codes and identifying details. Select **Analyse message**.
3. Read the risk level, warning signs and cited guidance. For payment requests, verify independently through a trusted channel. A low rating is not a guarantee.
4. Optionally save a summary or rate the result. Rating also saves the summary. **History** lets you delete entries; **Analytics** charts only this browser’s saved results. **Awareness centre** explains common scams and reporting options.

| Review extracted text | Understand an assessment |
| --- | --- |
| ![Editable OCR result](docs/screenshot-review.png) | ![Fictional prize assessment](docs/result.png) |

[Mobile layout](docs/mobile.png) · [Awareness centre](docs/awareness.png) · [Analytics with a fictional example](docs/analytics.png)

## How it works

```mermaid
flowchart LR
  A[Message] --> C[Review and mask text]
  B[Screenshot] --> O[In-browser OCR] --> C
  C --> D[FastAPI validation]
  D --> E[Spam classifier + safety checks]
  E --> F[FAISS guidance retrieval]
  F --> G[Risk, reasons and citations]
  F --> H[Optional local Qwen selection] --> G
  G -->|Save or rate| I[SQLite summaries]
```

| Layer | Technology and role |
| --- | --- |
| Interface | React, TypeScript, Vite, Tailwind CSS, Lucide and Recharts |
| Screenshot review | Tesseract.js with locally served English data; PNG or JPEG, up to 5 MiB and 16 megapixels |
| API and storage | Python, FastAPI, Pydantic, SQLAlchemy and SQLite |
| Classification | scikit-learn word and character TF-IDF with class-balanced logistic regression |
| Explanations | FAISS retrieval, LangChain prompt, optional local Ollama/Qwen and validated JSON |
| Verification | Pytest, Vitest, Playwright and GitHub Actions |

### What the model actually predicts

The SMS-2 classifier learns **spam versus ordinary SMS**, not fraud. Training includes 3,593 cleaned UCI messages plus 28 fictional examples. Separate, explicit rules identify possible categories and raise warnings for combinations such as a prize and an upfront fee. The four outcomes are low apparent risk, moderate risk, high risk and insufficient information.

| Evaluation | Result for the deployed classifier alone |
| --- | --- |
| Held-out UCI SMS, 771 messages | 98.44% accuracy, 94.51% precision, 92.47% recall, 93.48% F1 |
| Errors on that split | 7 missed spam messages and 5 false alarms |
| Fictional Zambia-focused development set | 4 of 8 suspicious messages detected; 1 of 8 ordinary messages flagged |

The local cases informed development. They are neither a blind test nor locally collected customer data. The [evaluation report](docs/MODEL_EVALUATION.md) separates the classifier from the warning rules and compares the baseline and MiniLM. **Do not interpret the UCI result as a Zambian fraud detection rate.**

## Run locally

Use Python 3.12, Node.js 22.18 or compatible newer Node 22, npm and Git. First setup needs internet access for dependencies and the checksum-verified UCI archive. No paid API key is required.

```sh
git clone --branch v1.0.0 https://github.com/Ncharity/safepay-ai.git
cd safepay-ai
```

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m backend.train
npm.cmd --prefix frontend ci
npm.cmd --prefix frontend run build
.venv/Scripts/python -m uvicorn backend.main:app --host 127.0.0.1 --port 8100 --no-access-log
```

If the Windows launcher is unavailable, use the path to your Python 3.12 executable instead of `py -3.12`.

**Linux / macOS**

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m backend.train
npm --prefix frontend ci
npm --prefix frontend run build
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8100 --no-access-log
```

Open [the checker](http://127.0.0.1:8100/) or [the API reference](http://127.0.0.1:8100/docs). Use Ctrl+C to stop. For later runs, only the server command is needed with the environment active. For frontend development use `npm --prefix frontend run dev` in another terminal.

**Optional local summaries:** install [Ollama](https://ollama.com), start its local service and run `ollama pull qwen2.5:0.5b`. The model selects a supplied reason and precaution; it cannot change the risk classification or supply URLs. Without Ollama, warning signs and citations still work. Set `SAFEPAY_LLM=0` to skip generation.

## Privacy and responsible use

Screenshots stay in the browser. The UI masks digits, common links and emails before sending text to the app server, but redaction is incomplete. The local LLM receives only server-generated labels and reviewed text. Saved summaries contain the date, category, risk, signs and optional feedback, not the submitted message. A browser cookie controls access; delete entries before clearing cookies. Anyone sharing that browser profile may see the summaries. Feedback does not retrain the model.

## Future improvements

These are research priorities, **not features of v1.0.0**:

- Evaluate the checker on consented, de-identified Zambian messages with independently reviewed labels. Keep related campaigns together so the same scam does not appear in both training and testing.
- Measure missed scams and false alarms separately for English, local languages and mixed-language messages before claiming broader language support.
- Test screenshot extraction on low-resolution images and check whether users understand the difference between **low apparent risk** and a verified payment.

## Verification and documentation

Run `python -m pytest -q` in the activated environment and `npm --prefix frontend test`. See [testing](docs/TESTING.md) for the browser check and optional transformer benchmark.

- [Scope](docs/PROJECT_BRIEF.md) · [Architecture](docs/ARCHITECTURE.md) · [API](docs/API_DOCUMENTATION.md) · [Deployment boundaries](docs/DEPLOYMENT.md)
- [Model card](docs/AI_MODEL_CARD.md) · [Data and licences](docs/DATASET_DOCUMENTATION.md) · [Development journal](docs/DEVELOPMENT_JOURNAL.md) · [Learning notes](docs/LEARNING_NOTES.md) · [Changelog](CHANGELOG.md)

**Dataset credit:** Almeida, T. & Hidalgo, J. (2011). [SMS Spam Collection](https://doi.org/10.24432/C5CC84), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Normalised, masked, deduplicated and supplemented with fictional training examples. Raw SMS and model weights are not distributed in this repository.
