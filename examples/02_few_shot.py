"""
Few-Shot Prompting
==================
Include a small number of input/output examples directly in the prompt,
teaching the model the format and style you expect.

When to use: Tasks where format or label consistency matters — sentiment
classification, entity extraction, custom tagging schemes.
"""

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash-lite"


def main():
    prompt = """Classify the sentiment. Reply with one word: Positive, Negative, or Neutral.

"I love this product!" → Positive
"Terrible experience." → Negative
"It was okay, I guess." → Neutral

"Absolutely blown away by the results!" →"""

    response = client.models.generate_content(model=MODEL, contents=prompt)
    print(response.text)
    # → Positive


if __name__ == "__main__":
    main()
