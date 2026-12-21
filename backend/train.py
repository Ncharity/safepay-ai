"""Run from project root: python -m backend.train"""

import hashlib
import json
import urllib.request
import zipfile
from collections import Counter
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_recall_fscore_support,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline, make_union

from .preprocess import clean

URL = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"
SHA = "1587ea43e58e82b14ff1f5425c88e17f8496bfcdb67a583dbff9eefaf9963ce3"


def dataset():
    path = Path("data/sms.zip")
    if not path.exists():
        urllib.request.urlretrieve(URL, path)
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Unexpected UCI archive; check provenance")
    rows = {}
    with zipfile.ZipFile(path) as archive:
        for line in archive.read("SMSSpamCollection").decode().split("\n"):
            if not line.strip():
                continue
            label, message = line.split("\t", 1)
            y = {"ham": 0, "spam": 1}[label]
            key = clean(message)
            if key and rows.setdefault(key, y) != y:
                rows[key] = None
    return [(m, y) for m, y in rows.items() if y is not None]


def split(rows, fraction):
    return train_test_split(
        rows, test_size=fraction, random_state=42, stratify=[y for _, y in rows]
    )


def evaluate(model, rows):
    x, y = zip(*rows)
    pred = model.predict(x)
    tn, fp, fn, tp = confusion_matrix(y, pred).ravel().tolist()
    p, r, f, _ = precision_recall_fscore_support(
        y, pred, average="binary", zero_division=0
    )
    return {
        "accuracy": accuracy_score(y, pred),
        "precision": p,
        "recall": r,
        "f1": f,
        "matrix": [[tn, fp], [fn, tp]],
        "fpr": fp / (fp + tn),
        "fnr": fn / (fn + tp),
    }


def train(augment=True):
    dev, test = split(dataset(), 0.15)
    train, val = split(dev, 3 / 17)
    local = [(clean(m), y) for y, m in json.loads(Path("data/zambia.json").read_text())]
    assert not set(dict(local)).intersection(dict(dev + test))
    if augment:
        from .examples import examples

        extra = [(clean(m), y) for m, y in examples()]
        assert not set(dict(extra)).intersection(dict(val + test + local))
        train.extend(extra)
    report = {
        "version": "sms-2" if augment else "sms-1",
        "counts": {
            k: dict(Counter(y for _, y in v))
            for k, v in zip(
                ["train", "validation", "test", "fictional"], [train, val, test, local]
            )
        },
    }
    models = {}
    for name in ["word", "hybrid"]:
        features = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
        if name == "hybrid":
            features = make_union(
                features,
                TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=2),
            )
        model = make_pipeline(
            features,
            LogisticRegression(class_weight="balanced", alpha=0.25, max_iter=500),
        )
        model.fit(*zip(*train))
        models[name] = model
        report[name] = {"validation": evaluate(model, val)}
    selected = max(models, key=lambda k: report[k]["validation"]["f1"])
    report["selected"] = selected
    for name, model in models.items():
        report[name].update(
            test=evaluate(model, test), fictional=evaluate(model, local)
        )
    if augment:
        joblib.dump(models[selected], "data/model.joblib")
    Path("docs/metrics.json" if augment else "docs/proxy.json").write_text(
        json.dumps(report, indent=2)
    )
    print(report)


if __name__ == "__main__":
    train(False)
    train()
