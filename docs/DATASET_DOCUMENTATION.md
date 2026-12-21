# Data and rights

Almeida, T. & Hidalgo, J. (2011). [SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection). UCI Machine Learning Repository, [DOI 10.24432/C5CC84](https://doi.org/10.24432/C5CC84), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original English corpus combines several sources, not a sample of Zambian mobile money users. No endorsement implied.

[Training](../backend/train.py) downloads the public ZIP and verifies SHA-256 before reading. Privacy edits: Unicode normalisation, removal of selected invisible characters, lowercasing, number/email/common URL substitution and whitespace folding. Only ham=0 and spam=1 accepted. Duplicate normalised texts collapse; conflicting keys are discarded. 5,135 distinct examples remain. Do not publish the raw archive or trained joblib; the latter can retain vocabulary and is unsafe to load from untrusted sources.

Seed 42, stratified splits: 3,593 train (3,161 ordinary, 432 spam), 771 validation and 771 test (678 ordinary, 93 spam each). Fit vectorisers on training only. Exact matches are separated, but related campaign templates may remain across splits. Grouping by campaign and time would be stronger.

SMS-2 adds [28 fictional training messages](../backend/examples.py), 20 suspicious and 8 ordinary. [16 fictional challenges](../data/zambia.json) use [label, message], 1 suspicious / 0 ordinary; never fitted. They were reviewed during development and are not independent evidence. No real local customer messages were collected. Obtain informed consent, remove identifying details, and independently adjudicate labels before any local field study.
