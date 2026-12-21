"""Small, reviewed guidance index. Publication dates refer to original pages."""

import faiss
from sklearn.feature_extraction.text import TfidfVectorizer

NCSC = "https://www.ncsc.gov.uk/collection/phishing-scams/spot-scams"
ZICTA = "https://www.zicta.zm/cyber-complaints"
entries = [
    (
        "account impersonation verification secret code payment request reversal uncertain legitimate",
        "Contact the organisation using details from its official website, not the message.",
    ),
    (
        "external link phishing spam wording account verification",
        "Avoid links in the message. Find the organisation’s website independently.",
    ),
    (
        "time pressure prize reward fee investment job advance returns",
        "Pause before acting. Urgency and excitement can discourage careful checks.",
    ),
    (
        "report complaint impersonation possible spam",
        "For communications complaints in Zambia, use ZICTA’s official complaints page.",
    ),
]
vectorizer = TfidfVectorizer()
matrix = vectorizer.fit_transform([k for k, _ in entries]).toarray().astype("float32")
index = faiss.IndexFlatIP(matrix.shape[1])
index.add(matrix)


def retrieve(summary):
    query = " ".join([summary["category"], *summary["signals"]])
    _, ids = index.search(vectorizer.transform([query]).toarray().astype("float32"), 2)
    best = int(ids[0][0])
    chosen = [best, 0 if best else 3]
    if summary["risk"] in ("Low apparent risk", "Insufficient information"):
        chosen = [0]
    return [
        {
            "text": entries[i][1],
            "source": "ZICTA" if i == 3 else "NCSC",
            "url": ZICTA if i == 3 else NCSC,
            "published": None if i == 3 else "2021-11-26",
        }
        for i in chosen
    ]
