import subprocess
import re
from config import ADB_PATH


def read_sms():
    result = subprocess.run(
        [ADB_PATH, "shell", "content", "query", "--uri", "content://sms/inbox"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore"
    )

    sms_data = result.stdout
    rows = sms_data.split("Row:")

    messages = []

    for row in rows:
        if "body=" in row:
            sender_match = re.search(r'address=(.*?),', row)
            body_match = re.search(r'body=(.*?), service_center=', row)

            if sender_match and body_match:
                sender = sender_match.group(1).strip()
                body = body_match.group(1).strip()
                messages.append((sender, body))

    return messages