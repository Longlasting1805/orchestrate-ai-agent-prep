
import unittest

from agent.registry import ToolRegistry
from agent.executor import ToolExecutor
from tools.calculator import calculate_total
from unittest.mock import Mock
from google.genai import types

from agent.engine import AgentEngine


class TestAgentComponents(unittest.TestCase):

    def setUp(self):
        self.registry = ToolRegistry()
        self.registry.register(calculate_total)
        self.executor = ToolExecutor(self.registry)

    def test_tool_registration(self):
        self.assertIn("calculate_total", self.registry.get_names())

    def test_tool_retrieval(self):
        self.assertIsNotNone(self.registry.get("calculate_total"))

    def test_successful_execution(self):
        result = self.executor.execute(
            "calculate_total",
            {"price": 450000, "quantity": 4},
        )
        self.assertEqual(result, "1800000")

    def test_unknown_tool_is_rejected(self):
        with self.assertRaises(ValueError):
            self.executor.execute("unknown_tool", {})

    def test_missing_argument_is_rejected(self):
        with self.assertRaises(ValueError):
            self.executor.execute(
                "calculate_total",
                {"price": 450000},
            )

    def test_negative_price_is_rejected(self):
        with self.assertRaises(ValueError):
            self.executor.execute(
                "calculate_total",
                {"price": -100, "quantity": 2},
            )

    def test_zero_quantity_is_rejected(self):
        with self.assertRaises(ValueError):
            self.executor.execute(
                "calculate_total",
                {"price": 450000, "quantity": 0},
            )

    def test_invalid_quantity_type_is_rejected(self):
        with self.assertRaises(ValueError):
            self.executor.execute(
                "calculate_total",
                {"price": 450000, "quantity": 2.5},
            )

    def test_duplicate_registration_is_rejected(self):
        with self.assertRaises(ValueError):
            self.registry.register(calculate_total)

    def test_unexpected_tool_failure_is_controlled(self):
        def failing_tool():
            raise Exception("Sensitive internal error")

        self.registry.register(failing_tool)

        with self.assertRaises(RuntimeError) as context:
            self.executor.execute("failing_tool", {})

        self.assertEqual(
            str(context.exception),
            "Tool 'failing_tool' failed during execution."
        )

    
    
    def test_agent_recovers_from_tool_failure(self):
        def failing_tool():
            raise Exception("Internal database failure")

        self.registry.register(failing_tool)

        client = Mock()

        function_call_response = types.Content(
            role="model",
            parts=[
                types.Part(
                    function_call=types.FunctionCall(
                        name="failing_tool",
                        args={},
                    )
                )
            ],
        )

        final_response = types.GenerateContentResponse(
            candidates=[
                types.Candidate(
                    content=types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(
                                text="I encountered a tool error but recovered."
                            )
                        ],
                    ),
                    finish_reason=types.FinishReason.STOP,
                    index=0,
                )
            ]
        )

        client.models.generate_content.side_effect = [
            types.GenerateContentResponse(
                candidates=[
                    types.Candidate(
                        content=function_call_response,
                        finish_reason=types.FinishReason.STOP,
                        index=0,
                    )
                ]
            ),
            final_response,
        ]

        agent = AgentEngine(
            client=client,
            model="test-model",
            registry=self.registry,
            max_steps=5,
        )

        result = agent.run("Run the failing tool.")

        self.assertEqual(
            result,
            "I encountered a tool error but recovered."
        )

        self.assertEqual(
            client.models.generate_content.call_count,
            2,
        )

        conversation = client.models.generate_content.call_args_list[1].kwargs["contents"]

        tool_response = next(
            part.function_response
            for content in conversation
            for part in content.parts
            if part.function_response is not None
        )

        self.assertIn(
            "failed during execution",
            str(tool_response.response)
        )




if __name__ == "__main__":
    unittest.main()
