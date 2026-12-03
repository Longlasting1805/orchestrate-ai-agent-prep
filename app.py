
import streamlit as st
import os
import logging

from dotenv import load_dotenv
from google import genai

from agent.engine import AgentEngine
from agent.registry import ToolRegistry
from tools.calculator import calculate_total


# Configuration
load_dotenv()

st.set_page_config(
    page_title="Orchestrate AI Agent",
    page_icon="🤖",
    layout="centered",
)

logging.basicConfig(level=logging.INFO)

st.title("🤖 Orchestrate AI Agent")
st.caption("An AI agent that can reason, select tools, and execute tasks.")


def get_setting(name: str, default: str | None = None):
    """Read configuration from environment variables or Streamlit secrets."""
    value = os.getenv(name)

    if value:
        return value

    try:
        return st.secrets.get(name, default)
    except Exception:
        return default


# Initialize the agent
def create_agent():
    api_key = get_setting("GEMINI_API_KEY")
    model = get_setting("GEMINI_MODEL", "gemini-3.5-flash-lite")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing.")

    if not model:
        raise RuntimeError("GEMINI_MODEL is missing.")

    client = genai.Client(api_key=api_key)

    registry = ToolRegistry()
    registry.register(calculate_total)

    return AgentEngine(
        client=client,
        model=model,
        registry=registry,
        max_steps=5,
    )


if "agent" not in st.session_state:
    try:
        st.session_state.agent = create_agent()
        st.session_state.messages = []
    except Exception as error:
        st.error(str(error))
        st.stop()


# Display conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
if prompt := st.chat_input("Ask the agent to perform a task..."):
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Agent is thinking and executing tools..."):
            try:
                response = st.session_state.agent.run(prompt)
                st.markdown(response)

                st.session_state.messages.append(
                    {"role": "assistant", "content": response}
                )

            except Exception as error:
                st.error(f"Agent error: {error}")


# Sidebar
with st.sidebar:
    st.header("About")
    st.write(
        "This application demonstrates a manually orchestrated "
        "AI agent with controlled tool execution."
    )

    st.subheader("Available tools")
    st.write("- calculate_total")

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.agent.clear_history()
        st.session_state.messages = []
        st.rerun()
