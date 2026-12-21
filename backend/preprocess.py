import re
import unicodedata


def clean(text):
    text = unicodedata.normalize("NFKC", text).lower()
    text = re.sub(r"[\u200b-\u200f\ufeff]", "", text)
    text = re.sub(r"\S+@\S+", " emailaddress ", text)
    text = re.sub(
        r"(?:https?://|www\.)\S+|\b[\w-]+\.(?:com|net|org|zm|xyz|top|link|co|info|ly)\b\S*",
        " weblink ",
        text,
    )
    text = re.sub(r"\+?\d(?:[\s().-]*\d)*", " number ", text)
    return " ".join(text.split())
