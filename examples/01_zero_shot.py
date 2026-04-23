"""
Zero-Shot Prompting
===================
Give the model a task with zero examples. It relies entirely on
what it learned during training.

When to use: Clear, well-defined tasks — translation, summarization,
classification of obvious cases.
"""

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash-lite"


def main():
    response = client.models.generate_content(
        model=MODEL,
        contents='Translate this to French: "The weather is nice today."',
    )
    print(response.text)
    # → « Le temps est beau aujourd'hui. »


if __name__ == "__main__":
    main()
