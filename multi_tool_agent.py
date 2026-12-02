
import os
from datetime import datetime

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


# TOOL 1: Calculate the total cost
def calculate_total(price: float, quantity: int) -> str:
    """Calculate the total cost of items.

    Args:
        price: Price of one item.
        quantity: Number of items.
    """
    total = price * quantity

    print("\n[CALCULATOR TOOL EXECUTED]")
    print(f"Total: ₦{total:,.2f}")

    return f"The total cost is ₦{total:,.2f}"


# TOOL 2: Get the current local time
def get_current_time() -> str:
    """Get the current local date and time."""
    current_time = datetime.now().astimezone()

    print("\n[TIME TOOL EXECUTED]")

    return current_time.strftime("%Y-%m-%d %H:%M:%S %Z")


# TOOL 3: Search our knowledge base
def search_knowledge_base(query: str) -> str:
    """Search the application's basic programming knowledge base.

    Args:
        query: The programming topic to search for.
    """
    knowledge = {
        "python": "Python is a high-level, general-purpose programming language.",
        "java": "Java is a class-based, object-oriented programming language.",
        "api": "An API allows different software systems to communicate.",
        "dependency injection": (
            "Dependency Injection is a design pattern where "
            "an object receives its dependencies from outside."
        )
    }

    print("\n[KNOWLEDGE BASE TOOL EXECUTED]")

    result = knowledge.get(
        query.lower().strip(),
        "No information found for that topic."
    )

    return result


# Give Gemini access to all three tools
TOOLS = [
    calculate_total,
    get_current_time,
    search_knowledge_base,
]

# Create a conversational agent with access to our tools
chat = client.chats.create(
    model=model,
    config=types.GenerateContentConfig(
        tools=TOOLS,
        temperature=0.2,
    ),
)


def ask_gemini(question: str) -> str:
    response = chat.send_message(question)

    return response.text or "No response generated."


if __name__ == "__main__":
    print("MULTI-TOOL AI AGENT")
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
