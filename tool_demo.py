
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


# This is our custom tool.
def calculate_total(price: float, quantity: int) -> str:
    """
    Calculate the total cost of items.

    Args:
        price: Price of one item.
        quantity: Number of items.
    """
    total = price * quantity

    print("\n[TOOL EXECUTED]")
    print(f"Price: ₦{price:,.2f}")
    print(f"Quantity: {quantity}")
    print(f"Total: ₦{total:,.2f}\n")

    return f"The total cost is ₦{total:,.2f}"


def ask_gemini(question: str) -> str:
    response = client.models.generate_content(
        model=model,
        contents=question,
        config=types.GenerateContentConfig(
            tools=[calculate_total],
            temperature=0.2,
        ),
    )

    return response.text or "No response generated."


if __name__ == "__main__":
    question = input("You: ").strip()

    if not question:
        print("Please enter a question.")
    else:
        try:
            answer = ask_gemini(question)
            print("\nGemini:\n")
            print(answer)

        except APIError as exc:
            print(f"API error: {exc}")
