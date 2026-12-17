from src.email_generator import Email


def validate_email(email_text):
    """
    Validate the structure of an AI-generated email.
    """

    required_sections = [
        "Subject:",
        "Greeting:",
        "Body:",
        "Closing:",
        "Signature:"
    ]

    for section in required_sections:
        if section not in email_text:
            return False

    return True


def parse_email(email_text):
    """
    Convert the generated email text into a structured Email object.
    """

    lines = email_text.splitlines()

    subject = ""
    greeting = ""
    body = ""
    closing = ""
    signature = ""

    current_section = None

    for line in lines:
        line = line.strip()

        if line.startswith("Subject:"):
            subject = line.replace("Subject:", "", 1).strip()
            current_section = "subject"

        elif line.startswith("Greeting:"):
            greeting = line.replace("Greeting:", "", 1).strip()
            current_section = "greeting"

        elif line.startswith("Body:"):
            body = line.replace("Body:", "", 1).strip()
            current_section = "body"

        elif line.startswith("Closing:"):
            closing = line.replace("Closing:", "", 1).strip()
            current_section = "closing"

        elif line.startswith("Signature:"):
            signature = line.replace("Signature:", "", 1).strip()
            current_section = "signature"

        elif line and current_section == "body":
            body += " " + line

    return Email(
        subject=subject,
        greeting=greeting,
        body=body,
        closing=closing,
        signature=signature
    )


if __name__ == "__main__":
    test_email = """
Subject: Test Email

Greeting: Dear Sir/Madam,

Body: This is a test email.

Closing: Best regards,

Signature: Adaline
"""

    if validate_email(test_email):
        print("Email validation: PASSED")
    else:
        print("Email validation: FAILED")
