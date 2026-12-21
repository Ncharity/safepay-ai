"""Optional CPU comparison with a pinned Hugging Face Sentence Transformer."""

import hashlib
import json
from pathlib import Path
from urllib.request import urlretrieve

import numpy as np
import onnxruntime as ort
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import normalize
from tokenizers import Tokenizer

from .examples import examples
from .train import clean, dataset, evaluate, split

REV = "1110a243fdf4706b3f48f1d95db1a4f5529b4d41"
BASE = f"https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/resolve/{REV}/"


def fetch(file, remote, digest):
    path = Path("data", file)
    if not path.exists():
        urlretrieve(BASE + remote, path)
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("Unexpected transformer file")
    return str(path)


def encode(texts):
    tokenizer = Tokenizer.from_file(
        fetch(
            "tokenizer.json",
            "tokenizer.json",
            "be50c3628f2bf5bb5e3a7f17b1f74611b2561a3a27eeab05e5aa30f411572037",
        )
    )
    tokenizer.enable_padding()
    tokenizer.enable_truncation(max_length=256)
    options = ort.SessionOptions()
    options.intra_op_num_threads = 3
    session = ort.InferenceSession(
        fetch(
            "encoder.onnx",
            "onnx/model_quint8_avx2.onnx",
            "b941bf19f1f1283680f449fa6a7336bb5600bdcd5f84d10ddc5cd72218a0fd21",
        ),
        options,
        providers=["CPUExecutionProvider"],
    )
    result = []
    for i in range(0, len(texts), 32):
        batch = tokenizer.encode_batch(texts[i : i + 32])
        ids = np.asarray([v.ids for v in batch], dtype=np.int64)
        masks = np.asarray([v.attention_mask for v in batch], dtype=np.int64)
        hidden = session.run(
            None,
            {
                "input_ids": ids,
                "attention_mask": masks,
                "token_type_ids": np.zeros_like(ids),
            },
        )[0]
        result.extend(
            normalize((hidden * masks[:, :, None]).sum(1) / masks.sum(1, keepdims=True))
        )
    return result


if __name__ == "__main__":
    dev, test = split(dataset(), 0.15)
    train, val = split(dev, 3 / 17)
    train.extend((clean(m), y) for m, y in examples())
    local = [(clean(m), y) for y, m in json.loads(Path("data/zambia.json").read_text())]
    parts = {"train": train, "validation": val, "test": test, "fictional": local}
    texts = sorted([m for rows in parts.values() for m, _ in rows], key=len)
    vectors = dict(zip(texts, encode(texts)))
    encoded = {k: [(vectors[m], y) for m, y in rows] for k, rows in parts.items()}
    model = LogisticRegression(class_weight="balanced", alpha=0.25, max_iter=500)
    model.fit(*zip(*encoded.pop("train")))
    report = {k: evaluate(model, rows) for k, rows in encoded.items()}
    Path("docs/transformer.json").write_text(json.dumps(report, indent=2))
    print(report)
