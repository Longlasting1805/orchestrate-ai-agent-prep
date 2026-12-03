# Orchestrate AI Agent

A manually orchestrated AI agent built with Python, Google's Gemini API, and Streamlit. The project demonstrates how an LLM can interpret user requests, select registered tools, execute functions safely, and generate responses based on tool results.

## Features

- Gemini-powered conversational AI
- Manual function-calling orchestration
- Dynamic tool registration
- Controlled tool execution and argument validation
- Error handling and recovery
- Maximum execution-step protection
- Conversation history
- Streamlit chat interface
- Unit tests for agent components and tools

## Project Structure

```text
orchestrate-preparation/
├── agent/
│   ├── __init__.py
│   ├── engine.py
│   ├── executor.py
│   └── registry.py
├── tools/
│   ├── __init__.py
│   └── calculator.py
├── app.py
├── main.py
├── run_agent.py
├── test_agent_components.py
├── test_tools.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Requirements

- Python 3.12+
- Gemini API key
- Google Gen AI Python SDK

## Setup

1. Clone the repository:

```bash
git clone https://github.com/Longlasting1805/orchestrate-ai-agent-prep.git
cd orchestrate-ai-agent-prep
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create your environment file:

```powershell
Copy-Item .env.example .env
```

5. Add your Gemini API key and model to `.env`:

```dotenv
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

## Run the Application

Launch the Streamlit interface:

```bash
python -m streamlit run app.py
```

## Run Tests

```bash
python -m unittest -v
```

## Example

User:

> Calculate the total cost of 4 laptops at 450000 naira each.

Agent:

> The total cost of 4 laptops at 450,000 naira each is 1,800,000 naira.

## Architecture

The application follows a controlled orchestration workflow:

1. The user submits a request.
2. Gemini interprets the request and selects an available tool.
3. The agent validates the requested tool and its arguments.
4. The executor runs the registered function.
5. The result is returned to Gemini.
6. Gemini generates a natural-language response.

## Security

- API credentials are stored in environment variables.
- `.env` is excluded from Git.
- Only registered tools can be executed.
- Tool arguments are validated before execution.
- Unexpected execution errors are handled safely.

## Technologies

- Python
- Google Gemini API
- Google Gen AI SDK
- Streamlit
- python-dotenv
- unittest

## License

This project is currently available for educational and demonstration purposes.