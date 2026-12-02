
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


# Our sample product catalogue
PRODUCTS = [
    {"name": "HP EliteBook", "price": 650000},
    {"name": "Lenovo ThinkPad", "price": 520000},
    {"name": "Dell Latitude", "price": 450000},
    {"name": "MacBook Air", "price": 1200000},
]


# TOOL 1: Search for the cheapest product
def search_cheapest_laptop() -> str:
    """Find the cheapest laptop in the product catalogue."""

    cheapest = min(PRODUCTS, key=lambda product: product["price"])

    print("\n[PRODUCT SEARCH TOOL EXECUTED]")
    print(f"Product: {cheapest['name']}")
    print(f"Price: ₦{cheapest['price']:,}")

    return (
        f"The cheapest laptop is {cheapest['name']}, "
        f"priced at ₦{cheapest['price']:,}."
    )


# TOOL 2: Calculate the total purchase cost
def calculate_total(price: float, quantity: int) -> str:
    """Calculate the total cost of purchasing multiple items.

    Args:
        price: Price of one item.
        quantity: Number of items to purchase.
    """

    total = price * quantity

    print("\n[CALCULATOR TOOL EXECUTED]")
    print(f"Price: ₦{price:,.2f}")
    print(f"Quantity: {quantity}")
    print(f"Total: ₦{total:,.2f}")

    return f"The total purchase cost is ₦{total:,.2f}."


TOOLS = [
    search_cheapest_laptop,
    calculate_total,
]


# Create our conversational agent
chat = client.chats.create(
    model=model,
    config=types.GenerateContentConfig(
        tools=TOOLS,
        temperature=0.2,
        system_instruction=(
            "You are a purchasing assistant. "
            "Use the product search tool to find the cheapest laptop "
            "before calculating its purchase cost. "
            "Use the actual price returned by the search tool. "
            "Never invent product prices."
        ),
    ),
)


def ask_gemini(question: str) -> str:
    response = chat.send_message(question)
    return response.text or "No response generated."


if __name__ == "__main__":
    print("SEQUENTIAL AI AGENT")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Agent stopped.")
            break

        if not question:
            print("Please enter a question.\n")
            continue

        try:
            answer = ask_gemini(question)
            print("\nGemini:")
            print(answer)
            print()

        except APIError as exc:
            print(f"API error: {exc}\n")
