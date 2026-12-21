"""Constrained local generation. Only server-owned evidence enters the prompt."""

import json
import os

import httpx
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, ConfigDict, Field


class Explanation(BaseModel):
    model_config = ConfigDict(extra="forbid")
    reason: str = Field(min_length=10, max_length=220)
    precaution: str = Field(min_length=10, max_length=220)


prompt = PromptTemplate.from_template(
    "Explain this possible {category} ({risk}) to a mobile money customer. "
    "Choose the most important reason from {reasons} and the most relevant "
    "precaution from {advice}. Copy both exactly as JSON. Never verify a sender."
)


def explain(summary, docs):
    if os.getenv("SAFEPAY_LLM", "1") == "0":
        return None
    reasons = list(summary["signals"].values()) or [
        "There is too little familiar wording to draw a conclusion."
        if summary["risk"] == "Insufficient information"
        else "The model found no strong spam pattern, but it can miss scams."
    ]
    advice = [d["text"] for d in docs]
    schema = Explanation.model_json_schema()
    schema["properties"]["reason"]["enum"] = reasons
    schema["properties"]["precaution"]["enum"] = advice
    payload = {
        "model": "qwen2.5:0.5b",
        "stream": False,
        "format": schema,
        "prompt": prompt.format(
            **summary, reasons=json.dumps(reasons), advice=json.dumps(advice)
        ),
        "options": {"temperature": 0, "num_predict": 150},
    }
    try:
        with httpx.Client(trust_env=False, timeout=15) as client:
            response = client.post("http://127.0.0.1:11434/api/generate", json=payload)
            response.raise_for_status()
            result = Explanation.model_validate_json(response.json()["response"])
        if result.reason in reasons and result.precaution in advice:
            return result.reason + " " + result.precaution
    except (httpx.HTTPError, ValueError, KeyError, TypeError):
        pass
    return None
