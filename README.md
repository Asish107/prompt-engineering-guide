# Prompt Engineering: A Practical Guide with Code Examples (Gemini API)

Whether you're building a chatbot, an AI agent, or a data extraction pipeline, how you talk to a language model matters enormously. The same model can give wildly different results depending on how your prompt is structured. That's what prompt engineering is about — and in this guide, we'll cover every major technique, with real Python code using the **Google Gemini API**.

---

## Setup

Install the SDK:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
GEMINI_API_KEY=your_api_key_here
```

> Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

---

## Techniques Covered

| # | Technique | File | Description |
|---|-----------|------|-------------|
| 1 | [Zero-Shot Prompting](#1-zero-shot-prompting) | [`examples/01_zero_shot.py`](examples/01_zero_shot.py) | Task with no examples |
| 2 | [Few-Shot Prompting](#2-few-shot-prompting) | [`examples/02_few_shot.py`](examples/02_few_shot.py) | Task with input/output examples |
| 3 | [Chain of Thought](#3-chain-of-thought-cot) | [`examples/03_chain_of_thought.py`](examples/03_chain_of_thought.py) | Step-by-step reasoning |
| 4 | [System Prompting](#4-system-prompting) | [`examples/04_system_prompt.py`](examples/04_system_prompt.py) | Persona and behavior rules |
| 5 | [Role & Behavior](#5-role--behavior) | [`examples/05_role_behavior.py`](examples/05_role_behavior.py) | Explicit role definition |
| 6 | [Context & Constraints](#6-context--constraints) | [`examples/06_context_constraints.py`](examples/06_context_constraints.py) | Background info and guardrails |
| 7 | [Structured Output](#7-structured-output) | [`examples/07_structured_output.py`](examples/07_structured_output.py) | JSON and schema-based responses |
| 8 | [Function Calling](#8-function-calling-tool-use) | [`examples/08_function_calling.py`](examples/08_function_calling.py) | Tool use and live data |
| 9 | [Streaming](#9-streaming-responses) | [`examples/09_streaming.py`](examples/09_streaming.py) | Real-time token output |
| 10 | [ReAct](#10-react-reasoning--acting) | [`examples/10_react.py`](examples/10_react.py) | Reasoning + acting loop |

---

## 1. Zero-Shot Prompting

**What it is:** You give the model a task with zero examples. It relies entirely on what it learned during training.

**When to use it:** Clear, well-defined tasks where the model is likely to have seen similar requests — translation, summarization, classification of obvious cases.

```python
response = client.models.generate_content(
    model=MODEL,
    contents='Translate this to French: "The weather is nice today."',
)
print(response.text)
# → « Le temps est beau aujourd'hui. »
```

Zero-shot is your starting point. If results aren't good enough, move on to few-shot.

---

## 2. Few-Shot Prompting

**What it is:** You include a small number of input/output examples directly in the prompt, teaching the model the format and style you expect.

**When to use it:** Tasks where format or label consistency matters — sentiment classification, entity extraction, custom tagging schemes.

```python
prompt = """Classify the sentiment. Reply with one word: Positive, Negative, or Neutral.

"I love this product!" → Positive
"Terrible experience." → Negative
"It was okay, I guess." → Neutral

"Absolutely blown away by the results!" →"""

response = client.models.generate_content(model=MODEL, contents=prompt)
print(response.text)
# → Positive
```

The examples don't just set the label — they also enforce the one-word output format. This is far more reliable than asking for it in instructions alone.

---

## 3. Chain of Thought (CoT)

**What it is:** You ask the model to reason through a problem step by step before giving a final answer. This surfaces the model's reasoning and dramatically improves accuracy on math, logic, and multi-step problems.

**When to use it:** Any task with intermediate reasoning steps — word problems, debugging, comparisons, planning.

```python
prompt = """A store sells apples for $1.20 each.
Maria buys 5 apples and pays with $10.
How much change does she get?
Think step by step."""

response = client.models.generate_content(model=MODEL, contents=prompt)
print(response.text)
# → Step 1: Cost of 5 apples = 5 × $1.20 = $6.00
#   Step 2: Change = $10.00 − $6.00 = $4.00
#   Maria gets $4.00 in change.
```

The phrase "think step by step" is a remarkably effective trigger. For harder tasks, you can be even more explicit: "Show each step of your reasoning before giving the final answer."

---

## 4. System Prompting

**What it is:** A special instruction block that defines the model's persona, behavior rules, and constraints — separate from the user's actual message. Everything in the system prompt applies to every response automatically.

**When to use it:** Any production deployment — customer support bots, domain-specific assistants, apps where you need consistent behavior.

```python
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
```

Think of the system prompt as the contract the model operates under. Role, context, and constraints all live here.

---

## 5. Role & Behavior

**What it is:** A subset of system prompting — explicitly telling the model *who* it is and *how* it should behave. Defining a role anchors the model's tone, expertise level, and communication style.

**When to use it:** Any time you want the model to consistently inhabit a persona.

```python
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
```

The role shapes everything — vocabulary, confidence level, what the model volunteers vs. waits to be asked.

---

## 6. Context & Constraints

**What it is:** Providing background information the model needs (context), and setting explicit rules on what it can and cannot do (constraints).

**When to use it:** Always, in real applications. Context prevents the model from making assumptions; constraints prevent it from going off-script.

```python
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
```

The distinction: context is about *what the model knows*, constraints are about *what the model does*.

---

## 7. Structured Output

**What it is:** Instructing the model to respond in a specific format — JSON, XML, a table — so the output can be directly parsed and used in code.

**When to use it:** Data extraction, classification pipelines, anything where the response feeds into another system.

### Prompt-Based Approach

```python
prompt = """Extract the person's name, city, and job from this text.
Return a JSON object only. No explanation, no markdown fences.

"Hi, I'm Sarah. I'm a designer based in Berlin."
"""

response = client.models.generate_content(model=MODEL, contents=prompt)
parsed = json.loads(response.text)
print(parsed)
# → {"name": "Sarah", "city": "Berlin", "job": "designer"}
```

### Schema-Based Approach (More Robust)

```python
class PersonInfo(typing.TypedDict):
    name: str
    city: str
    job: str

response = client.models.generate_content(
    model=MODEL,
    contents='Extract info: "Hi, I\'m Sarah. I\'m a designer based in Berlin."',
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=PersonInfo,
    ),
)
print(response.text)
# → {"name": "Sarah", "city": "Berlin", "job": "designer"}
```

The schema mode is more robust — the model is constrained to match your exact shape.

---

## 8. Function Calling (Tool Use)

**What it is:** You define tools (functions) the model can choose to call. The model doesn't execute them — it outputs a structured call request, you run the function, and you send the result back for the model to use in its final answer.

**When to use it:** Any time the model needs live data or needs to take an action — fetching weather, querying a database, sending a message.

```python
# Define the tool
get_weather_tool = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="get_weather",
            description="Get current weather for a city.",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "location": types.Schema(
                        type=types.Type.STRING,
                        description="City name, e.g. 'Paris'",
                    )
                },
                required=["location"],
            ),
        )
    ]
)
```

Function calling is what turns a model into an *agent* — something that can interact with real systems.

> See [`examples/08_function_calling.py`](examples/08_function_calling.py) for the complete multi-turn implementation.

---

## 9. Streaming Responses

**What it is:** Instead of waiting for the complete response, you receive tokens as they're generated — character by character, in real time.

**When to use it:** Any user-facing application. Streaming dramatically improves perceived responsiveness.

```python
response = client.models.generate_content_stream(
    model=MODEL,
    contents="Tell me a short fun fact about the ocean.",
)

for chunk in response:
    print(chunk.text, end="", flush=True)
```

For chat interfaces, streaming is essentially always the right choice.

---

## 10. ReAct (Reasoning + Acting)

**What it is:** A prompting pattern for agents that interleaves reasoning and action in a loop. The model thinks, then acts (calls a tool), then observes the result, then thinks again — until it has a final answer.

**When to use it:** Complex agentic tasks where the model needs to decide *which* tool to call, and *when*, based on intermediate results.

In a real ReAct loop, you'd parse the model's output, actually call the tools, and feed the observations back in a conversation loop.

> See [`examples/10_react.py`](examples/10_react.py) for the full pattern.

---

## Putting It All Together

These techniques aren't mutually exclusive — real production systems combine them:

- A **system prompt** sets role, context, and constraints.
- **Few-shot examples** are included in the system prompt for format consistency.
- **Chain of thought** is triggered on complex queries.
- **Function calling** connects the model to live data.
- **Structured output** makes responses machine-parseable.
- **Streaming** keeps the UX snappy.
- **ReAct** orchestrates multi-step agentic workflows.

Start simple (zero-shot), measure where it falls short, then layer in the techniques that address those gaps. Prompt engineering is iterative — your first prompt is rarely your best one.

---

## Project Structure

```
prompt-engineering-guide/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
└── examples/
    ├── 01_zero_shot.py
    ├── 02_few_shot.py
    ├── 03_chain_of_thought.py
    ├── 04_system_prompt.py
    ├── 05_role_behavior.py
    ├── 06_context_constraints.py
    ├── 07_structured_output.py
    ├── 08_function_calling.py
    ├── 09_streaming.py
    └── 10_react.py
```

---

## License

MIT

---

*All examples use the `google-genai` Python SDK. For full API reference, see the [Gemini API documentation](https://ai.google.dev/gemini-api/docs).*
