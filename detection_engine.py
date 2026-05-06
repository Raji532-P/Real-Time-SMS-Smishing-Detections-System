suspicious_keywords = [
    "otp", "urgent", "click", "verify",
    "lottery", "prize", "bank",
    "update", "suspend", "offer"
]


def detect_smishing(message):
    risk_score = 0
    message = message.lower()

    for word in suspicious_keywords:
        if word in message:
            risk_score += 1

    if "http://" in message or "https://" in message:
        risk_score += 2

    if risk_score >= 3:
        return "SMISHING", risk_score
    elif risk_score == 2:
        return "SUSPICIOUS", risk_score
    else:
        return "SAFE", risk_score