
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing")

if not model:
    raise RuntimeError("GEMINI_MODEL is missing")

client = genai.Client(api_key=api_key)


# TOOL 1: Product search
PRODUCTS = [
    {"name": "HP EliteBook", "price": 650000},
    {"name": "Lenovo ThinkPad", "price": 520000},
    {"name": "Dell Latitude", "price": 450000},
    {"name": "MacBook Air", "price": 1200000},
]


def search_cheapest_laptop() -> str:
    """Find the cheapest laptop in the product catalogue."""

    cheapest = min(PRODUCTS, key=lambda p: p["price"])

    print("\n[PRODUCT SEARCH EXECUTED]")

    return (
        f"{cheapest['name']} costs "
        f"₦{cheapest['price']:,}."
    )


# TOOL 2: Calculator
def calculate_total(price: float, quantity: int) -> str:
    """Calculate the total cost of purchasing multiple items.

    Args:
        price: Price of one item.
        quantity: Number of items.
    """

    if price < 0 or quantity < 1:
        raise ValueError("Invalid price or quantity.")

    total = price * quantity

    print("\n[CALCULATOR EXECUTED]")

    return f"Total cost: ₦{total:,.2f}"


# Explicit tool allowlist
TOOL_FUNCTIONS = {
    "search_cheapest_laptop": search_cheapest_laptop,
    "calculate_total": calculate_total,
}


# Disable automatic execution.
# Our Python code will execute the requested functions.
CONFIG = types.GenerateContentConfig(
    tools=list(TOOL_FUNCTIONS.values()),
    automatic_function_calling=(
        types.AutomaticFunctionCallingConfig(disable=True)
    ),
    temperature=0.2,
)


def ask_agent(question: str, max_steps: int = 5) -> str:

    # Start with the user's message.
    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=question)],
        )
    ]

    for step in range(max_steps):

        print(f"\n[AGENT STEP {step + 1}]")

        response = client.models.generate_content(
            model=model,
            contents=contents,
            config=CONFIG,
        )

        # Check whether Gemini requested any tools.
        function_calls = response.function_calls

        # No tool requested: return the final answer.
        if not function_calls:
            return response.text or "No response generated."

        # Preserve Gemini's tool-call message.
        contents.append(response.candidates[0].content)

        function_response_parts = []

        # Our application executes the requested tools.
        for call in function_calls:

            print(f"[TOOL REQUESTED]: {call.name}")

            function = TOOL_FUNCTIONS.get(call.name)

            if function is None:
                result = {"error": "Tool is not permitted."}
            else:
                try:
                    result = function(**dict(call.args or {}))
                    result = {"result": result}

                except Exception as exc:
                    result = {"error": str(exc)}

            function_response_parts.append(
                types.Part.from_function_response(
                    name=call.name,
                    response=result,
                )
            )

        # Send tool results back to Gemini.
        contents.append(
            types.Content(
                role="user",
                parts=function_response_parts,
            )
        )

    return "Agent stopped: maximum tool steps reached."


if __name__ == "__main__":

    print("MANUALLY CONTROLLED AI AGENT")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Agent stopped.")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            answer = ask_agent(question)

            print("\nGemini:")
            print(answer)
            print()

        except APIError as exc:
            print(f"API error: {exc}\n")
