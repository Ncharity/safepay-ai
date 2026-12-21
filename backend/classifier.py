import re

import joblib

from .preprocess import clean

model = joblib.load("data/model.joblib")
vocab = model[0].transformer_list[0][1].vocabulary_


def assess(message):
    t = clean(message)
    score = model.predict_proba([t])[0, 1]
    signals = {}

    def has(pattern):
        return re.search(pattern, t) is not None

    secret = has(
        r"\b(pin|otp|password|passcode|one.time code|security code|verification code|code that)\b"
    )
    warning = has(r"(never|do not|don't|dont)\s+(give|share|disclose|send|reveal)")
    # A safety disclaimer should not suppress a second request for a code.
    requests = re.sub(
        r"(never|do not|don't|dont)\s+(give|share|disclose|send|reveal)", "", t
    )
    credentials = secret and bool(
        re.search(
            r"\b(share|give|reply|enter|send|read|provide|tell|confirm|reveal|need|needs|submit|forward|requesting)\b",
            requests,
        )
    )
    changed_contact = has(
        r"\b(new|other|different|replacement) (line|sim|number|phone)\b"
    )
    link = has("weblink")
    urgency = has(
        r"\b(urgent\w*|immediately|hurry|now|expire\w*|suspend\w*|within|blocked|locked)\b"
    )
    verify = has(r"verif\w*|reactivate|unlock|kyc|suspend\w*|confirm your account")
    fee = has(r"\b(fees?|upfront|clearance charge|deposit required)\b")
    prize = has(r"\b(won|winner|prize|jackpot|winnings|lottery|reward)\b")
    investment = has(
        r"guaranteed (profit|returns)|double your|triple your|overnight returns"
    )
    reversal = has(
        r"by mistake|wrong (number|line|account)|reverse it|send (it |the money )?back|accidental payment"
    )
    pay = has(r"\b(pay|transfer|deposit|send|refund|reverse|wire)\b") and has(
        r"money|cash|funds|k\s*number|kwacha|number|payment|refund|deposit"
    )
    job = has(r"\b(job|employment|interview|recruitment|vacancy)\b")
    if changed_contact:
        signals["Changed contact details"] = (
            "A familiar name on a new number may be an impersonation. Call the original number independently."
        )
    if credentials:
        signals["Request for a secret code"] = (
            "Someone with your PIN or one-time code could authorise a transaction."
        )
    if reversal:
        signals["Unexpected reversal"] = (
            "A refund request can arrive even when no money reached your wallet."
        )
    if prize:
        signals["Prize or reward claim"] = (
            "An unexpected reward can be used to lure you into paying or sharing details."
        )
    if fee:
        signals["Fee mentioned"] = (
            "A fee before receiving a benefit can leave you out of pocket."
        )
    if investment:
        signals["Unrealistic returns"] = (
            "Promises of fast, guaranteed profits hide the risk of losing your deposit."
        )
    if link:
        signals["External link"] = (
            "A link can lead to a lookalike sign-in page. Its destination has not been verified."
        )
    if urgency:
        signals["Time pressure"] = (
            "A short deadline can discourage you from checking the request."
        )
    if pay and not warning:
        signals["Payment language"] = (
            "Confirm the recipient and amount independently before transferring money."
        )
    if verify and not warning:
        signals["Account verification"] = (
            "An account warning can be used to collect login details."
        )
    if score >= 0.5:
        signals["Spam-like wording"] = (
            "The model recognised patterns from spam texts. Promotions can also match."
        )
    high = (
        credentials
        or reversal
        or investment
        or (changed_contact and pay)
        or (fee and (prize or job or pay))
        or (link and (verify or urgency or prize))
        or (pay and urgency)
    )
    words = re.findall(r"[^\W\d_]+", t)
    known = sum(w in vocab and w != "number" for w in words)
    if high:
        risk = "High risk"
    elif signals:
        risk = "Moderate risk"
    elif (
        known < 3
        or known < len(words) * 0.4
        or score > 0.28
        or (secret and not warning)
    ):
        risk = "Insufficient information"
    else:
        risk = "Low apparent risk"
    category = next(
        (
            label
            for match, label in [
                (credentials, "Account impersonation"),
                (reversal, "Reversal request"),
                (changed_contact, "Possible impersonation"),
                (job and fee, "Job-related scam"),
                (prize, "Prize notification"),
                (investment, "Investment promotion"),
                (fee, "Advance fee"),
                (link, "Possible phishing"),
                (verify and not warning, "Account verification"),
                (pay and not warning, "Payment request"),
                (score >= 0.5, "Possible spam"),
                (risk == "Low apparent risk", "Potentially legitimate"),
            ]
            if match
        ),
        "Uncertain",
    )
    return {"category": category, "risk": risk, "signals": signals}
