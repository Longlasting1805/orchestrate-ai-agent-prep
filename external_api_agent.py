
import os
import requests

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
model = os.getenv("GEMINI_MODEL")



def get_todo(todo_id: int) -> str:
    """Retrieve a task from an external API.

    Args:
        todo_id: The ID of the task to retrieve.
    """

    if not isinstance(todo_id, int) or todo_id < 1:
        return "Error: Task ID must be a positive integer."

    url = f"https://jsonplaceholder.typicode.com/todos/{todo_id}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        print("\n[EXTERNAL API TOOL EXECUTED]")
        print(f"Retrieved task: {data['title']}")

        return (
            f"Task ID: {data['id']}\n"
            f"Title: {data['title']}\n"
            f"Completed: {data['completed']}"
        )

    except requests.Timeout:
        return "Error: The external API took too long to respond."

    except requests.HTTPError as exc:
        return f"Error: The external API returned an HTTP error: {exc}"

    except requests.ConnectionError:
        return "Error: Could not connect to the external API."

    except requests.RequestException as exc:
        return f"Error: An unexpected API request error occurred: {exc}"



chat = client.chats.create(
    model=model,
    config=types.GenerateContentConfig(
        tools=[get_todo],
        temperature=0.2,
        system_instruction=(
            "You are an assistant that retrieves task information. "
            "Use the external API tool when asked about a task."
        ),
    ),
)


def ask_agent(question: str) -> str:
    response = chat.send_message(question)
    return response.text or "No response generated."


if __name__ == "__main__":
    print("EXTERNAL API AGENT")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        try:
            print("\nGemini:")
            print(ask_agent(question))
        except requests.RequestException as exc:
            print(f"External API error: {exc}")
        except Exception as exc:
            print(f"Error: {exc}")
