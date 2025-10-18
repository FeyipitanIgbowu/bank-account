import unittest

from models.account import Account
from models.exceptions import WeakPassword, WithdrawalMinimum, InsufficientBalance, WithdrawalLimit


class AccountTest(unittest.TestCase):
    def test_that_you_can_deposit_money(self):
        self.account = Account(1022334455, 50000, )
        response = self.account.fund_account(1022334455, 20000)
        self.assertEqual(response, "Your new balance is 70000")

    def test_that_you_cannot_fund_an_account_that_has_a_wrong_account_number(self):
        self.account = Account(1022334455, 50000)
        with self.assertRaises(ValueError):
            self.account.fund_account(1022334450, 20000)

    def test_it_actually_generates_account_number(self):
        account = Account(1022334450, 20000)
        response = account.generate_account_number()
        acc_number = account.owner["account_number"]

        self.assertIsNotNone(acc_number)
        self.assertIsInstance(acc_number, int)
        self.assertGreaterEqual(acc_number, 10 ** 9)
        self.assertLess(acc_number, 10 ** 10)

    def test_that_you_can_withdraw_from_your_account(self):
        account = Account(1022334455, 20000)
        response = account.withdraw(1022334455, 10000)
        self.assertEqual(response, "Your new balance is 10000")

    def test_that_you_cannot_withdraw_more_than_the_account_in_the_account(self):
        account = Account(1022334455, 20000)
        with self.assertRaises(InsufficientBalance):
            account.withdraw(1022334455, 30000)

    def test_that_you_cannot_withdraw_a_negative_amount(self):
        account = Account(1022334455, 20000)
        with self.assertRaises(WithdrawalMinimum):
            account.withdraw(1022334455, -10000)

    def test_that_you_cannot_exceed_daily_transaction_of_50000(self):
        account = Account(1022334455, 100000)
        with self.assertRaises(WithdrawalLimit):
            account.withdraw(1022334455, 60000)

    def test_that_you_can_exceed_the_daily_transaction_amount_with_nin(self):
        account = Account(1022334455, 100000)
        account.verify_nin(12345678910)
        self.assertEqual(account.withdraw(1022334455, 70000), "Your new balance is 30000")

    def test_that_you_can_check_account_balance(self):
        account = Account(1022334455, 100000)
        response = account.get_account_balance(1022334455)
        self.assertEqual(response, "Your Account Balance is 100000")