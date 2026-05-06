import subprocess
import re

adb_path = r"C:\Semester_Implementations_1\platform-tools\adb.exe"

# Suspicious keywords
suspicious_keywords = [
    "otp", "urgent", "click", "verify", "win",
    "lottery", "prize", "account", "bank",
    "update", "suspend", "limited", "offer"
]

def detect_smishing(message):
    risk_score = 0

    # Convert to lowercase
    message = message.lower()

    # Keyword check
    for word in suspicious_keywords:
        if word in message:
            risk_score += 1

    # URL detection
    if "http://" in message or "https://" in message:
        risk_score += 2

    # Final decision
    if risk_score >= 3:
        return "SMISHING", risk_score
    elif risk_score == 2:
        return "SUSPICIOUS", risk_score
    else:
        return "SAFE", risk_score


# Run ADB command
result = subprocess.run(
    [adb_path, "shell", "content", "query", "--uri", "content://sms/inbox"],
    capture_output=True,
    text=True,
    encoding="utf-8",
    errors="ignore"
)

sms_data = result.stdout
rows = sms_data.split("Row:")

for row in rows:
    if "body=" in row:
        sender_match = re.search(r'address=(.*?),', row)
        body_match = re.search(r'body=(.*?), service_center=', row)

        if sender_match and body_match:
            sender = sender_match.group(1)
            body = body_match.group(1)

            classification, score = detect_smishing(body)

            print("Sender:", sender)
            print("Message:", body)
            print("Risk Score:", score)
            print("Classification:", classification)
            print("-" * 60)