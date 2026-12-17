# AI Email Automation

A command-line tool that writes a complete email from a **topic, recipient and tone**, then checks and splits the AI's output into a structured email object. Built with **Python**, **Azure OpenAI** and **Pydantic**.

## How it works

```
Topic + recipient + tone
          │
          ▼
Azure OpenAI ──► email text in a fixed format
          │        (Subject / Greeting / Body / Closing / Signature)
          ▼
validate_email ──► are all 5 section labels present?
          │
          ▼
parse_email ──► Pydantic Email model (every section must be non-empty)
          │
          ▼
Structured email printed section by section
```

1. **Generate:** the prompt asks the model for an email in an exact 5-section format and tells it not to invent facts.
2. **Validate:** checks that all five section labels are in the output.
3. **Parse:** reads each section into a Pydantic `Email` model. Multi-line bodies are joined, and an empty section is caught and reported instead of crashing.

## Features

- AI email generation with a chosen tone (professional, friendly or formal)
- Fixed output format: Subject, Greeting, Body, Closing, Signature
- Two-step check: section labels present, then every section non-empty (Pydantic)
- Error handling for failed API calls, empty AI replies and empty sections
- Execution logging to `logs/email_automation.log`

## Example

```
Enter the email topic: Leave request for Friday
Enter the recipient: Ms. Rao
Enter the tone (professional/friendly/formal): professional

===== VALIDATING EMAIL =====
Email validation: PASSED

===== STRUCTURED EMAIL =====
Subject: ...
Greeting: Dear Ms. Rao,
Body: ...
Closing: Best regards,
Signature: ...
```

## Project structure

```text
ai-email-automation/
├── src/
│   ├── __init__.py
│   ├── email_generator.py   # Pydantic Email model + Azure OpenAI call
│   └── email_validator.py   # section check + parsing into Email
├── main.py                  # command-line flow and logging
├── requirements.txt
├── .env.example
└── .gitignore
```

The `logs/` folder is created automatically on first run.

## Tech stack

`Python` · `Azure OpenAI` · `OpenAI Python SDK` · `Pydantic` · `python-dotenv` · `logging`

## Setup

1. Create an Azure OpenAI resource and a chat model deployment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill in your own values. Never commit `.env`.
4. Run from the project folder:
   ```bash
   python main.py
   ```

## Possible improvements

- Use the model's structured output (JSON) mode to return the `Email` fields directly
- Retry generation automatically when validation fails
- Send the email through an email API after review
