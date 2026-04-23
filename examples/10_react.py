"""
ReAct (Reasoning + Acting)
==========================
A prompting pattern for agents that interleaves reasoning and action in
a loop. The model thinks, then acts (calls a tool), then observes the
result, then thinks again — until it has a final answer.

When to use: Complex agentic tasks where the model needs to decide
*which* tool to call, and *when*, based on intermediate results.
"""

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash-lite"


def main():
    system = """You are a helpful agent. For each question, follow this loop until you can answer:

Thought: <your reasoning about what to do next>
Action: <tool_name>(<args>)   ← or write "Final Answer" if you already know
Observation: <result of the action>
... repeat as needed ...
Final Answer: <your answer>

Available tools:
- search(query: str) → returns web search results
- calculator(expression: str) → evaluates a math expression
"""

    response = client.models.generate_content(
        model=MODEL,
        config=types.GenerateContentConfig(system_instruction=system),
        contents="What is the square root of the population of Iceland?",
    )
    print(response.text)
    # → Thought: I need Iceland's population first.
    #   Action: search("Iceland population 2024")
    #   Observation: ~376,000
    #   Thought: Now I calculate sqrt(376000).
    #   Action: calculator("sqrt(376000)")
    #   Observation: ≈ 613.2
    #   Final Answer: The square root of Iceland's population is approximately 613.


if __name__ == "__main__":
    main()
