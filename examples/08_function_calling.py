"""
Function Calling (Tool Use)
===========================
Define tools (functions) the model can choose to call. The model doesn't
execute them — it outputs a structured call request, you run the function,
and you send the result back for the model to use in its final answer.

When to use: Any time the model needs live data or needs to take an action —
fetching weather, querying a database, sending a message.
"""

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash-lite"


def main():
    # Step 1: Define the tool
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

    # Step 2: First call — model decides to use the tool
    response = client.models.generate_content(
        model=MODEL,
        contents="What's the weather like in Paris right now?",
        config=types.GenerateContentConfig(tools=[get_weather_tool]),
    )

    function_call = response.candidates[0].content.parts[0].function_call
    print(f"Model called: {function_call.name}({dict(function_call.args)})")
    # → Model called: get_weather({'location': 'Paris'})

    # Step 3: Execute your function (simulated here)
    weather_data = {"temp": "18°C", "condition": "Partly cloudy"}

    # Step 4: Second call — send the result back
    contents = [
        types.Content(
            role="user",
            parts=[types.Part(text="What's the weather like in Paris?")],
        ),
        types.Content(
            role="model",
            parts=[types.Part(function_call=function_call)],
        ),
        types.Content(
            role="user",
            parts=[
                types.Part(
                    function_response=types.FunctionResponse(
                        name="get_weather",
                        response=weather_data,
                    )
                )
            ],
        ),
    ]

    final = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=types.GenerateContentConfig(tools=[get_weather_tool]),
    )
    print(final.text)
    # → It's currently 18°C and partly cloudy in Paris.


if __name__ == "__main__":
    main()
