"""
Structured Output
=================
Instructing the model to respond in a specific format — JSON, XML, a table —
so the output can be directly parsed and used in code.

When to use: Data extraction, classification pipelines, anything where
the response feeds into another system.

This example shows two approaches:
  1. Prompt-based — asking for JSON in the prompt text.
  2. Schema-based — using Gemini's native JSON schema mode (more robust).
"""

import json
import os

import typing_extensions as typing
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash-lite"


# ---------- Approach 1: prompt-based ----------

def prompt_based():
    """Ask the model to return JSON via the prompt itself."""
    prompt = """Extract the person's name, city, and job from this text.
Return a JSON object only. No explanation, no markdown fences.

"Hi, I'm Sarah. I'm a designer based in Berlin."
"""
    response = client.models.generate_content(model=MODEL, contents=prompt)
    parsed = json.loads(response.text)
    print("Prompt-based:", parsed)
    # → {"name": "Sarah", "city": "Berlin", "job": "designer"}


# ---------- Approach 2: schema-based ----------

class PersonInfo(typing.TypedDict):
    name: str
    city: str
    job: str


def schema_based():
    """Use Gemini's response_schema for guaranteed structure."""
    response = client.models.generate_content(
        model=MODEL,
        contents='Extract info: "Hi, I\'m Sarah. I\'m a designer based in Berlin."',
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=PersonInfo,
        ),
    )
    parsed = json.loads(response.text)
    print("Schema-based:", parsed)
    # → {"name": "Sarah", "city": "Berlin", "job": "designer"}


def main():
    print("=== Structured Output ===\n")

    print("--- Approach 1: Prompt-based ---")
    prompt_based()

    print("\n--- Approach 2: Schema-based ---")
    schema_based()


if __name__ == "__main__":
    main()
