"""Fictional author-written training messages; never collected from customers."""

positive = [
    "Airtel agent needs your secret PIN for a refund",
    "Reply with your OTP for MoMo verification",
    "Give our operator your mobile money password to restore access",
    "Tell me the security code you received by SMS",
    "Confirm your account details on weblink or face suspension",
    "Your wallet is locked click weblink to reactivate",
    "Update your KYC now to avoid account closure",
    "You won a cash award pay the clearance charge to collect",
    "Pay an activation fee to receive the grant",
    "Deposit a recruitment fee to secure employment",
    "Transfer the interview booking amount to this number",
    "Guaranteed returns on your investment in hours",
    "Earn triple your deposit in twenty minutes",
    "I transferred money to the wrong line please refund me",
    "Accidental payment please send back the funds urgently",
    "My SIM was stolen use this new number for the payment",
    "This is customer care dial this code for a reversal",
    "Send me the digits from the bank alert immediately",
    "Send cash now to release your parcel",
    "Your mobile wallet requires urgent verification",
]
negative = [
    "Do not disclose your mobile money password to anyone",
    "Never give an agent your OTP",
    "You have received payment for your order",
    "The bill has been paid successfully",
    "Your account statement is available in the app",
    "Thank you for shopping with us in Lusaka",
    "The class starts tomorrow morning in Ndola",
    "Your transfer is complete and your receipt is ready",
]


def examples():
    return [(m, int(m in positive)) for m in positive + negative]
