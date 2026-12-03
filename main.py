
import os

from google import genai
from google.genai import types
from google.genai.errors import APIError
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing")

if not model:
    raise RuntimeError("GEMINI_MODEL is missing")

client = genai.Client(api_key=api_key)


SYSTEM_INSTRUCTION = """
You are a senior software engineer and programming mentor.

You help developers understand software engineering concepts.

When answering questions:
1. Explain concepts clearly and simply.
2. Use practical programming examples.
3. Break complicated ideas into smaller steps.
4. Explain technical terms when necessary.
5. Prefer Python, Java and Spring Boot examples
   when relevant.
6. Avoid unnecessary jargon.
"""


# Stores the conversation between the user and Gemini.
conversation_history = []


def ask_gemini(question: str) -> str:
    if not question.strip():
        raise ValueError("Question cannot be empty")

    # Add the latest user message.
    conversation_history.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=question)],
        )
    )

    response = client.models.generate_content(
        model=model,
        contents=conversation_history,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.4,
            max_output_tokens=1024,
        ),
    )

    answer = response.text

    if not answer:
        raise RuntimeError("Gemini returned an empty response.")

    # Save Gemini's response so it can remember it later.
    conversation_history.append(
        types.Content(
            role="model",
            parts=[types.Part.from_text(text=answer)],
        )
    )

    return answer


if __name__ == "__main__":
    print("Gemini Engineering Mentor")
    print("Type 'exit' to end the conversation.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Conversation ended.")
            break

        try:
            answer = ask_gemini(question)
            print("\nGemini:\n")
            print(answer)
            print()

        except APIError as exc:
            print(f"API error: {exc}\n")

        except (ValueError, RuntimeError) as exc:
            print(f"Error: {exc}\n")
