"""
Streaming Responses
===================
Instead of waiting for the complete response, receive tokens as they're
generated — character by character, in real time.

When to use: Any user-facing application. Streaming dramatically improves
perceived responsiveness.
"""

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash-lite"


def main():
    response = client.models.generate_content_stream(
        model=MODEL,
        contents="Tell me a short fun fact about the ocean.",
    )

    for chunk in response:
        print(chunk.text, end="", flush=True)
    print()  # newline at the end


if __name__ == "__main__":
    main()
