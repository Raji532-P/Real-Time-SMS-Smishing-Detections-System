import time
from sms_reader import read_sms
from detection_engine import detect_smishing
from database import init_db, insert_message

# Store processed messages to avoid duplicates
processed_messages = set()


def main():

    # Initialize database
    init_db()

    print("📡 Real-Time SMS Monitoring Started...\n")

    try:
        while True:

            # Read SMS messages
            messages = read_sms()

            for sender, body in messages:

                unique_id = sender + body

                # Avoid duplicate processing
                if unique_id not in processed_messages:

                    processed_messages.add(unique_id)

                    # Detect smishing
                    score, classification = detect_smishing(body)

                    # Save to database
                    insert_message(sender, body, score, classification)

                    # Display result
                    print("Sender:", sender)
                    print("Message:", body)
                    print("Risk Score:", score)
                    print("Classification:", classification)
                    print("-" * 60)

            # Wait before next check
            time.sleep(10)

    except KeyboardInterrupt:
        print("\n🛑 Monitoring stopped safely.")


if __name__ == "__main__":
    main()