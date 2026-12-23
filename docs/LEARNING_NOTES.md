# Learning notes
- **Supervised NLP:** a label supplies the target, not the explanation. TF-IDF downweights common words. Character fragments can still match a spelling variation. Logistic regression learns weights from examples; balancing increases the influence of the smaller spam class.
- **Transformers:** [MiniLM comparison](../backend/compare.py) uses contextual token vectors, ignores padding when averaging and normalises each sentence vector. A new linear classifier learns on those vectors. This tests frozen representations, not full fine-tuning.
- **Evaluation:** recall asks how many threats were caught; precision asks how many alerts matched the positive label. F1 balances both, but costs differ. The challenge set shows why a spam score is not a fraud probability.
- **OCR and REST:** browser OCR turns pixels into editable text. A user can fix a mistaken amount before POST. The API separates ephemeral processing from opt-in storage.
- **RAG and prompt design:** retrieve reviewed material before generating. Give the model only allowed facts, validate its selection, and retain a deterministic fallback. Structure alone would not make invented advice true.
- **Product decisions:** a visible uncertain state is safer than forcing a verdict. Inspect incorrect ratings by category to prioritise independently labelled tests, not to retrain on unverified claims.

## Reading the release numbers

On the UCI test set, 86 of 93 spam messages were caught. That gives 86 / (86 + 7) = 92.47% recall. Five ordinary messages also triggered the classifier, so precision was 86 / (86 + 5) = 94.51%. These denominators answer different questions. A simple always-ordinary prediction would already get 678 / 771 = 87.94% accuracy and catch no spam.

The policy audit is a different experiment. The changed-contact rule was added after seeing case 7. It is a useful regression check, not an independent estimate of how often a new scam will be detected. Reproducing the same result confirms repeatability, not generalisation.
