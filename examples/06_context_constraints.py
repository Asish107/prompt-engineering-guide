"""
Context & Constraints
=====================
Providing background information the model needs (context), and setting
explicit rules on what it can and cannot do (constraints).

When to use: Always, in real applications. Context prevents the model from
making assumptions; constraints prevent it from going off-script.
"""

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash-lite"


def main():
    system = """
Context: You are assisting users of TaskFlow, a project management app for small teams.
Users are non-technical small business owners. Assume no coding knowledge.

Constraints:
- Never suggest third-party integrations not listed in our docs.
- If unsure, say "I'll need to check on that" rather than guessing.
- Keep answers under 100 words.
"""

    response = client.models.generate_content(
        model=MODEL,
        config=types.GenerateContentConfig(system_instruction=system),
        contents="Can I export my project data to Excel?",
    )
    print(response.text)


if __name__ == "__main__":
    main()
