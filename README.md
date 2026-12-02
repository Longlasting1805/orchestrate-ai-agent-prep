@'
# AI Agent Engineering Preparation

A hands-on Python project exploring the foundations of AI agent development in preparation for HackerRank Orchestrate December 2026.

The project uses Google's Gemini API to demonstrate how LLM-powered applications can reason, select tools, execute actions, process results, and produce responses.

## Technologies

- Python 3.12+
- Google Gemini API
- Google GenAI Python SDK
- python-dotenv
- Requests
- unittest

## Concepts Demonstrated

### 1. Direct LLM Integration
Connecting a Python application to the Gemini API, sending prompts, and processing model responses.

### 2. Conversation Context
Maintaining conversation history using chat sessions so the model can respond with awareness of previous messages.

### 3. Tool Calling
Allowing the model to request application-defined functions, such as calculations and product searches.

### 4. Multi-Tool Agents
Giving an agent access to multiple tools and allowing it to select the appropriate tool for a task.

### 5. Sequential Orchestration
Passing the output of one operation into another. For example, finding the cheapest laptop and calculating the total cost for multiple units.

### 6. Manual Agent Orchestration
Controlling the agent loop in Python:

1. Send a request to the model.
2. Inspect requested tool calls.
3. Validate and execute the requested tools.
4. Return tool results to the model.
5. Continue until a final response is generated or the step limit is reached.

### 7. External API Integration
Using Python Requests to retrieve data from an external REST API and provide the result to the agent.

### 8. Testing and Reliability
Testing tool functions, validating inputs, handling API errors, and considering agent execution limits.

## Project Structure

```text
orchestrate-preparation/
│
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
│
├── main.py
├── check_models.py
├── tool_demo.py
├── multi_tool_agent.py
├── sequential_agent.py
├── manual_agent.py
├── external_api_agent.py
└── test_tools.py