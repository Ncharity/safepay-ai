# Data and rights

Almeida, T. & Hidalgo, J. (2011). [SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection). UCI Machine Learning Repository, [DOI 10.24432/C5CC84](https://doi.org/10.24432/C5CC84), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original English corpus combines several sources, not a sample of Zambian mobile money users. No endorsement implied.

[Training](../backend/train.py) downloads the public ZIP and verifies SHA-256 before reading. Privacy edits: Unicode normalisation, removal of selected invisible characters, lowercasing, number/email/common URL substitution and whitespace folding. Only ham=0 and spam=1 accepted. Duplicate normalised texts collapse; conflicting keys are discarded. 5,135 distinct examples remain. Do not publish the raw archive or trained joblib; the latter can retain vocabulary and is unsafe to load from untrusted sources.

Seed 42, stratified splits: 3,593 train (3,161 ordinary, 432 spam), 771 validation and 771 test (678 ordinary, 93 spam each). Fit vectorisers on training only. Exact matches are separated, but related campaign templates may remain across splits. Grouping by campaign and time would be stronger.

SMS-2 adds [28 fictional training messages](../backend/examples.py), 20 suspicious and 8 ordinary. [16 fictional challenges](../data/zambia.json) use [label, message], 1 suspicious / 0 ordinary; never fitted. They were reviewed during development and are not independent evidence. No real local customer messages were collected. Obtain informed consent, remove identifying details, and independently adjudicate labels before any local field study.

## Version 1.0.0 rights review · 23 December 2026

UCI lists CC BY 4.0. The citation above identifies the creators and source, links the licence and states how the data was changed. Retain that credit and mark further modifications if sharing adapted data. Do not imply endorsement. The synthetic examples are project-authored fixtures, not UCI observations or verified incidents.

The following are separate dependencies, not additional scam training datasets:

| Component | Source and licence | Distribution |
| --- | --- | --- |
| Frozen MiniLM comparator | [Hugging Face model card](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2), Apache-2.0 | Optional, fetched and verified by the benchmark |
| Local Qwen 2.5 0.5B | [Model card](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct), Apache-2.0 | Optional Ollama download |
| Tesseract English OCR | [Language repository](https://github.com/naptha/tessdata), Apache-2.0; [npm wrapper](https://www.npmjs.com/package/@tesseract.js-data/eng) 1.0.0 declares MIT | Installed during npm setup and copied to the local build |

This is a source-only release. No external weights, raw SMS, vendored packages or compiled bundle are included. Preserve applicable copyright, licence and notice files when redistributing dependencies. The dataset licence does not license the entire application.
