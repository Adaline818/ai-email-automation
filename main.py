import logging
import os

from pydantic import ValidationError

from src.email_generator import generate_email
from src.email_validator import validate_email, parse_email


os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/email_automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


print("===== AI EMAIL AUTOMATION =====\n")

logging.info("Email automation started.")

topic = input("Enter the email topic: ")
recipient = input("Enter the recipient: ")
tone = input("Enter the tone (professional/friendly/formal): ")

logging.info("User input received.")

print("\nGenerating email...\n")

logging.info("Starting AI email generation.")

email_text = generate_email(
    topic=topic,
    recipient=recipient,
    tone=tone
)

if not email_text:
    logging.error("Email generation failed.")
    print("Email generation failed.")
    exit()

logging.info("Email generated successfully.")

print("===== GENERATED EMAIL =====")
print(email_text)

print("\n===== VALIDATING EMAIL =====")

if validate_email(email_text):

    logging.info("Email validation passed.")

    print("Email validation: PASSED")

    try:
        structured_email = parse_email(email_text)
    except ValidationError as error:
        logging.warning(f"Email has an empty section: {error}")
        print("Email structure check: FAILED (one or more sections are empty)")
        exit()

    print("\n===== STRUCTURED EMAIL =====")
    print("Subject:", structured_email.subject)
    print("Greeting:", structured_email.greeting)
    print("Body:", structured_email.body)
    print("Closing:", structured_email.closing)
    print("Signature:", structured_email.signature)

    logging.info("Email successfully parsed and structured.")

else:

    logging.warning("Email validation failed.")

    print("Email validation: FAILED")