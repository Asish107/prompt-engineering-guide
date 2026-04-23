"""
System Prompting
================
A special instruction block that defines the model's persona, behavior
rules, and constraints — separate from the user's actual message.

When to use: Any production deployment — customer support bots,
domain-specific assistants, apps where you need consistent behavior.
"""

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash-lite"


def main():
    response = client.models.generate_content(
        model=MODEL,
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are a friendly customer support agent for AcmeCo. "
                "Only answer questions about our products. "
                "Always respond in under 3 sentences. "
                "Never discuss competitors."
            )
        ),
        contents="How do I reset my password?",
    )
    print(response.text)
    # → To reset your password, go to the login page and click "Forgot Password."
    #   You'll receive an email with a reset link within a few minutes.
    #   Let me know if you need further help!


if __name__ == "__main__":
    main()
