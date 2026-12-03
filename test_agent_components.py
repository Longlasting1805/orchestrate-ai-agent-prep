
import unittest

from agent.registry import ToolRegistry
from agent.executor import ToolExecutor
from tools.calculator import calculate_total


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


if __name__ == "__main__":
    unittest.main()
