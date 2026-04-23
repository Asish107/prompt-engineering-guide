"""
Chain of Thought (CoT)
======================
Ask the model to reason through a problem step by step before giving
a final answer. This dramatically improves accuracy on math, logic,
and multi-step problems.

When to use: Any task with intermediate reasoning steps — word problems,
debugging, comparisons, planning.
"""

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash-lite"


def main():
    prompt = """A store sells apples for $1.20 each.
Maria buys 5 apples and pays with $10.
How much change does she get?
Think step by step."""

    response = client.models.generate_content(model=MODEL, contents=prompt)
    print(response.text)
    # → Step 1: Cost of 5 apples = 5 × $1.20 = $6.00
    #   Step 2: Change = $10.00 − $6.00 = $4.00
    #   Maria gets $4.00 in change.


if __name__ == "__main__":
    main()
