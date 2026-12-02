
import unittest

from manual_agent import (
    calculate_total,
    search_cheapest_laptop,
)


class TestAgentTools(unittest.TestCase):

    def test_calculate_total(self):
        result = calculate_total(350000, 4)

        self.assertEqual(
            result,
            "Total cost: ₦1,400,000.00"
        )

    def test_calculate_total_with_one_item(self):
        result = calculate_total(500000, 1)

        self.assertEqual(
            result,
            "Total cost: ₦500,000.00"
        )

    def test_calculate_total_rejects_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_total(-1000, 2)

    def test_calculate_total_rejects_zero_quantity(self):
        with self.assertRaises(ValueError):
            calculate_total(1000, 0)

    def test_search_cheapest_laptop(self):
        result = search_cheapest_laptop()

        self.assertEqual(
            result,
            "Dell Latitude costs ₦450,000."
        )


if __name__ == "__main__":
    unittest.main()
