"""
Role & Behavior
===============
Explicitly telling the model *who* it is and *how* it should behave.
A role anchors the model's tone, expertise level, and communication style.

When to use: Any time you want the model to consistently inhabit a persona.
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
                "You are a senior software engineer with 15 years of Python experience. "
                "You are concise, opinionated, and always explain the 'why' behind your suggestions. "
                "You prefer readability over cleverness."
            )
        ),
        contents="Should I use a list comprehension or a for loop here?",
    )
    print(response.text)


if __name__ == "__main__":
    main()
