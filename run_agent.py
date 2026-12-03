
import os

from dotenv import load_dotenv
from google import genai
import logging

from agent.engine import AgentEngine
from agent.registry import ToolRegistry
from tools.calculator import calculate_total


def main():
    load_dotenv()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing from .env")

    if not model:
        raise RuntimeError("GEMINI_MODEL is missing from .env")

    client = genai.Client(api_key=api_key)

    registry = ToolRegistry()
    registry.register(calculate_total)

    agent = AgentEngine(
        client=client,
        model=model,
        registry=registry,
        max_steps=5,
    )

    print("\nORCHESTRATE AI AGENT")
    print("Ask the agent to perform a task.")
    print("Example: Find the cost of 4 laptops at ₦450,000 each.")
    print("Type 'exit' to quit.\n")

    while True:
        user_message = input("You: ").strip()

        if user_message.lower() == "exit":
            print("Agent stopped.")
            break

        try:
            answer = agent.run(user_message)
            print(f"\nAgent: {answer}\n")

        except Exception as error:
            print(f"\nAgent error: {error}\n")


if __name__ == "__main__":
    main()
