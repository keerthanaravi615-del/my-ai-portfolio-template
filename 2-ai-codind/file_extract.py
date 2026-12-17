
import os
import json
import fitz
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

# Connect to Groq
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

client = Groq(api_key=api_key)


def read_invoice(file_path):
    """Extract text from a PDF invoice."""
    text = ""

    try:
        document = fitz.open(file_path)

        for page in document:
            text += page.get_text()

        document.close()

        return text.strip()

    except Exception as error:
        raise ValueError(f"Unable to read PDF: {error}")


def extract_invoice_details(invoice_text):
    """Use Groq AI to extract structured invoice details."""

    if not invoice_text.strip():
        raise ValueError("The invoice contains no readable text.")

    prompt = f"""
    Extract invoice information from the following invoice text.

    Return ONLY valid JSON with these fields:

    {{
        "company_name": "",
        "customer_name": "",
        "invoice_number": "",
        "invoice_date": "",
        "billing_address": "",
        "payment_method": "",
        "payment_status": "",
        "subtotal": null,
        "tax_amount": null,
        "total_amount": null,
        "currency": "",
        "due_date": ""
    }}

    Rules:
    - Do not guess missing information.
    - Use null for missing numerical values.
    - Use "Not found" for missing text values.
    - Keep amounts as numbers, without currency symbols.
    - Identify the currency separately.
    - Return only JSON, without Markdown.

    Invoice text:
    {invoice_text}
    """

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        result = response.choices[0].message.content

        # Remove possible Markdown code fences
        result = result.replace("```json", "").replace("```", "").strip()

        details = json.loads(result)

        return details

    except json.JSONDecodeError:
        raise ValueError("AI returned invalid JSON. Please try again.")

    except Exception as error:
        raise RuntimeError(f"Groq AI extraction failed: {error}")
