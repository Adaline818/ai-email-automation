import os

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field


load_dotenv()


class Email(BaseModel):
    subject: str = Field(..., min_length=1)
    greeting: str = Field(..., min_length=1)
    body: str = Field(..., min_length=1)
    closing: str = Field(..., min_length=1)
    signature: str = Field(..., min_length=1)


def create_client():
    """
    Create an Azure OpenAI client using the v1 API.
    """

    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")

    client = OpenAI(
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        base_url=f"{endpoint.rstrip('/')}/openai/v1/"
    )

    return client


def generate_email(topic, recipient, tone):
    """
    Generate a structured email using Azure OpenAI.
    """

    try:
        client = create_client()

        deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT")

        prompt = f"""
You are an AI email writing assistant.

Create a professional email using the information below.

Topic:
{topic}

Recipient:
{recipient}

Tone:
{tone}

Return the email using EXACTLY this format:

Subject: <subject>

Greeting: <greeting>

Body: <body>

Closing: <closing>

Signature: <signature>

Requirements:
- Keep the email professional.
- Keep the information accurate.
- Do not invent facts.
- Keep each section clearly separated.
- Do not add extra sections.
"""

        response = client.chat.completions.create(
            model=deployment_name,
            messages=[
                {
                    "role": "system",
                    "content": "You generate structured professional emails."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        email_text = response.choices[0].message.content

        if not email_text:
            print("AI returned an empty email.")
            return None

        return email_text.strip()

    except Exception as error:
        print(f"Error generating email: {error}")
        return None
