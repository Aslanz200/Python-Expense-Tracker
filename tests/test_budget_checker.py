import unittest
from budget_checker import check_budget, format_result


class BudgetCheckerTests(unittest.TestCase):

    def test_01_normal_expense(self):
        result = check_budget("10000", "3500")
        self.assertTrue(result["approved"])
        self.assertEqual(result["remaining"], 6500)

    def test_02_exact_budget(self):
        result = check_budget("5000", "5000")
        self.assertTrue(result["approved"])
        self.assertEqual(result["remaining"], 0)

    def test_03_budget_exceeded(self):
        result = check_budget("5000", "6000")
        self.assertFalse(result["approved"])
        self.assertEqual(result["remaining"], -1000)

    def test_04_minimum_amount(self):
        result = check_budget("1", "1")
        self.assertTrue(result["approved"])
        self.assertEqual(result["remaining"], 0)

    def test_05_negative_expense(self):
        with self.assertRaises(ValueError):
            check_budget("5000", "-100")

    def test_06_zero_budget(self):
        with self.assertRaises(ValueError):
            check_budget("0", "100")

    def test_07_non_numeric_input(self):
        with self.assertRaises(ValueError):
            check_budget("5000", "abc")

    def test_08_empty_input(self):
        with self.assertRaises(ValueError):
            check_budget("", "100")

    def test_09_zero_expense(self):
        with self.assertRaises(ValueError):
            check_budget("5000", "0")

    def test_10_decimal_input(self):
        with self.assertRaises(ValueError):
            check_budget("10000", "12.5")

    def test_11_repeated_operations(self):
        check_budget("5000", "6000")
        result = check_budget("10000", "3500")
        self.assertTrue(result["approved"])
        self.assertEqual(result["remaining"], 6500)

    def test_12_underscore_input(self):
        with self.assertRaises(ValueError):
            check_budget("1_000", "350")

    def test_13_excessive_amount(self):
        with self.assertRaises(ValueError):
            check_budget("9999999999999999", "350")

    def test_14_float_argument(self):
        with self.assertRaises(ValueError):
            check_budget("1000", 350.75)

    def test_15_boolean_argument(self):
        with self.assertRaises(ValueError):
            check_budget("1000", True)

    def test_16_leading_plus_sign(self):
        with self.assertRaises(ValueError):
            check_budget("+1000", "350")

    def test_17_whitespace_input(self):
        with self.assertRaises(ValueError):
            check_budget(" 1000 ", "350")

    def test_18_maximum_valid_amount(self):
        result = check_budget("999999999999999", "1")
        self.assertEqual(result["remaining"], 999999999999998)

    def test_19_approved_output(self):
        result = check_budget("1000", "350")
        self.assertEqual(
            format_result(result),
            "Expense approved. Remaining budget: $650"
        )

    def test_20_rejected_output(self):
        result = check_budget("1000", "1200")
        self.assertEqual(
            format_result(result),
            "Budget exceeded. Deficit: $200"
        )

    def test_21_error_message(self):
        with self.assertRaisesRegex(
            ValueError, "Enter positive whole numbers."
        ):
            check_budget("1000", "-50")


    def test_22_excessive_budget_message(self):
        with self.assertRaises(ValueError) as context:
            check_budget("9999999999999999", "350")

        self.assertEqual(
            str(context.exception),
            "Amount must not exceed 15 digits."
        )

    def test_23_excessive_expense_message(self):
        with self.assertRaises(ValueError) as context:
            check_budget("1000", "9999999999999999")

        self.assertEqual(
            str(context.exception),
            "Amount must not exceed 15 digits."
        )

    def test_24_maximum_amount_accepted(self):
        result = check_budget(
            "999999999999999",
            "999999999999999"
        )
        self.assertTrue(result["approved"])
        self.assertEqual(result["remaining"], 0)

    def test_25_original_validation_message(self):
        for value in ["abc", "-50", "0", "", "12.5"]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError) as context:
                    check_budget("1000", value)

                self.assertEqual(
                    str(context.exception),
                    "Enter positive whole numbers."
                )



if __name__ == "__main__":
    unittest.main()