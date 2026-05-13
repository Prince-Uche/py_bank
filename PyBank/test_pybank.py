import unittest

import pybank


class MyTestCase(unittest.TestCase):

    def test_that_email_has_at_least_8_characters(self):
        self.assertTrue(pybank.validate_email("12@45678"))

    def test_that_email_cant_start_with_at_symbol(self):
        self.assertFalse(pybank.validate_email("@2@45678"))

    def test_that_email_cant_end_with_at_symbol(self):
        self.assertFalse(pybank.validate_email("12@4567@"))

    def test_that_email_cant_have_less_than_8_characters(self):
        self.assertFalse(pybank.validate_email("12@45"))

    def test_that_final_account_balance_is_valid(self):
        transactions = [2000,-1000,2000]
        account_balance = pybank.calculate_balance(transactions)
        self.assertEqual(account_balance, 3000)

    def test_that_final_account_balance_can_not_be_less_than_zero(self):
        transactions = [-2000,-1000,-2000]
        with self.assertRaises(ValueError):
            pybank.calculate_balance(transactions)

    def test_that_an_empty_transaction_list_returns_zero(self):
        transactions = []
        account_balance = pybank.calculate_balance(transactions)
        self.assertEqual(account_balance, 0)

    def test_that_password_is_strong(self):
        password = "1234567@8"
        check_password = pybank.is_strong_password(password)
        self.assertTrue(check_password)

    def test_that_invalid_password_is_false(self):
        password = "12345"
        check_password = pybank.is_strong_password(password)
        self.assertFalse(check_password)

    def test_for_valid_interest(self):
        compound_interest = pybank.compute_compound_interest(1000, 0.05, 3)
        self.assertEqual(compound_interest, 1157.63)

    def test_that_it_rounds_to_two_decimal_places(self):
        compound_interest = pybank.compute_compound_interest(500, 0.07, 2)
        self.assertEqual(compound_interest, 572.45)

    def test_for_negative_rate(self):
        with self.assertRaises(ValueError):
            pybank.compute_compound_interest(1000, -0.05, 5)

    def test_for_invalid_years(self):
        with self.assertRaises(ValueError):
            pybank.compute_compound_interest(1000, 0.05, 0)

    def test_for_valid_transaction_summary_input(self):
        transactions = [
            ["credit", 2000],
            ["debit", 500],
            ["credit", 300],
        ]
        expected = [
            ["total_credits", 2300],
            ["total_debits", 500],
            ["net_balance", 1800],
            ["transaction_count", 3]
        ]
        transaction_summary = pybank.get_transaction_summary(transactions)
        self.assertEqual(transaction_summary, expected)

    def test_only_credits(self):
        transactions = [["credit", 100], ["credit", 200]]
        expected = [
            ["total_credits", 300],
            ["total_debits", 0],
            ["net_balance", 300],
            ["transaction_count", 2]
        ]
        transaction_summary = pybank.get_transaction_summary(transactions)
        self.assertEqual(transaction_summary, expected)

    def test_only_debits(self):
        transactions = [["debit", 50], ["debit", 25]]
        expected = [
            ["total_credits", 0],
            ["total_debits", 75],
            ["net_balance", -75],
            ["transaction_count", 2]
        ]
        transaction_summary = pybank.get_transaction_summary(transactions)
        self.assertEqual(transaction_summary, expected)

    def test_invalid_transaction_type(self):
        transactions = [["remove", 100]]
        with self.assertRaises(ValueError):
            pybank.get_transaction_summary(transactions)

if __name__ == '__main__':
    unittest.main()
