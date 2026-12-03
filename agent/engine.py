
from google import genai
from google.genai import types

from agent.executor import ToolExecutor
from agent.registry import ToolRegistry


class AgentEngine:
    """Runs a controlled Gemini tool-calling loop."""

    def __init__(
        self,
        client: genai.Client,
        model: str,
        registry: ToolRegistry,
        max_steps: int = 5,
    ):
        self.client = client
        self.model = model
        self.registry = registry
        self.executor = ToolExecutor(registry)
        self.max_steps = max_steps
        self.history = []

    def clear_history(self):
        """Clear the current conversation history."""
        self.history.clear()

    def _build_tool_declarations(self):
        declarations = []

        for function in self.registry.get_all():
            schema = types.FunctionDeclaration.from_callable(
                client=self.client,
                callable=function,
                use_json_schema=True,
            )
            declarations.append(schema)

        return declarations

    def run(self, user_message: str) -> str:
        if not user_message.strip():
            raise ValueError("User message cannot be empty.")

        self.history.append(
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=user_message)],
            )
        )

        contents = self.history

        tools = [
            types.Tool(
                function_declarations=self._build_tool_declarations()
            )
        ]

        for step in range(self.max_steps):
            response = self.client.models.generate_content(
                model=self.model,
                contents=contents,
                config=types.GenerateContentConfig(
                    tools=tools,
                    automatic_function_calling=types.AutomaticFunctionCallingConfig(
                        disable=True
                    ),
                ),
            )

            if not response.candidates:
                raise RuntimeError("Gemini returned no response candidates.")

            candidate = response.candidates[0]
            contents.append(candidate.content)

            function_calls = [
                part.function_call
                for part in candidate.content.parts
                if part.function_call
            ]

            if not function_calls:
                return response.text or "The agent returned an empty response."

            for function_call in function_calls:
                arguments = dict(function_call.args or {})

                try:
                    result = self.executor.execute(
                        function_call.name,
                        arguments,
                    )
                    tool_result = {"result": result}

                except (ValueError, TypeError, RuntimeError) as error:
                    tool_result = {"error": str(error)}

                contents.append(
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_function_response(
                                name=function_call.name,
                                response=tool_result,
                            )
                        ],
                    )
                )

        raise RuntimeError(
            f"Agent exceeded its maximum of {self.max_steps} steps."
        )
