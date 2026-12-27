import unittest

from finance_toolkit import (
    compound_amount,
    compound_interest,
    current_ratio,
    debt_to_equity,
    future_value,
    loan_emi,
    net_profit_margin,
    present_value,
    simple_interest,
)


class FinanceToolkitTests(unittest.TestCase):
    def test_simple_interest(self):
        self.assertAlmostEqual(simple_interest(10000, 5, 2), 1000)

    def test_compound_amount_and_interest(self):
        self.assertAlmostEqual(compound_amount(10000, 5, 2), 11025)
        self.assertAlmostEqual(compound_interest(10000, 5, 2), 1025)

    def test_emi_zero_interest(self):
        self.assertAlmostEqual(loan_emi(12000, 0, 1), 1000)

    def test_emi_positive_interest(self):
        self.assertGreater(loan_emi(500000, 8.5, 5), 0)

    def test_present_and_future_value(self):
        self.assertAlmostEqual(present_value(11000, 10, 1), 10000)
        self.assertAlmostEqual(future_value(10000, 10, 1), 11000)

    def test_ratios(self):
        self.assertAlmostEqual(current_ratio(150000, 75000), 2)
        self.assertAlmostEqual(debt_to_equity(200000, 100000), 2)
        self.assertAlmostEqual(net_profit_margin(25000, 200000), 12.5)

    def test_invalid_denominators(self):
        with self.assertRaises(ValueError):
            current_ratio(100, 0)
        with self.assertRaises(ValueError):
            debt_to_equity(100, 0)
        with self.assertRaises(ValueError):
            net_profit_margin(10, 0)

    def test_negative_inputs(self):
        with self.assertRaises(ValueError):
            simple_interest(-1, 5, 2)


if __name__ == "__main__":
    unittest.main()
