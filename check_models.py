
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=api_key)

print("Checking models available to your API key...\n")

for model_info in client.models.list():
    actions = getattr(model_info, "supported_actions", []) or []

    if "generateContent" in actions:
        print(model_info.name)
