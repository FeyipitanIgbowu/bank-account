import random
from datetime import date
from models.exceptions import WithdrawalMinimum, InsufficientBalance, WithdrawalLimit


class Account:
    def __init__(self, account_number, account_balance, nin=None):
        self.owner = {
            "account_number": account_number,
            "account_balance": account_balance
        }
        self.daily_withdrawal = 0
        self.last_withdrawal_date = None
        self.daily_withdrawal_limit = 50000
        self.nin = nin
        self.nin_verified = False

    def account_number_validation(self, account_number):
        if self.owner["account_number"] != account_number:
            raise ValueError("Account Number is Invalid, please try again")

    def generate_account_number(self):
        account_number = random.randint(10**9, 10**10)
        self.owner["account_number"] = account_number
        return f"Your Account Number is {account_number}"

    def fund_account(self, account_number, funding_amount):
        self.account_number_validation(account_number)
        self.owner["account_balance"] += funding_amount
        return f"Your new balance is {self.owner['account_balance']}"

    def withdraw(self, account_number, withdrawal_amount):
        self.account_number_validation(account_number)
        self.set_maximum_withdrawal_amount(withdrawal_amount)

        if withdrawal_amount < 100:
            raise WithdrawalMinimum("The minimum withdrawal amount is #100")

        if withdrawal_amount > self.owner["account_balance"]:
            raise InsufficientBalance("Insufficient balance")

        self.owner["account_balance"] -= withdrawal_amount
        return f"Your new balance is {self.owner['account_balance']}"

    def get_account_balance(self, account_number):
        self.account_number_validation(account_number)
        return f"Your Account Balance is {self.owner["account_balance"]}"

    def set_maximum_withdrawal_amount(self, withdrawal_amount):
        today = date.today()
        if self.last_withdrawal_date != today:
            self.daily_withdrawal = 0
            self.last_withdrawal_date = today

        if self.nin and not self.nin_verified:
            self.verify_nin(self.nin)

        if self.daily_withdrawal + withdrawal_amount > self.daily_withdrawal_limit:
            raise WithdrawalLimit(f"The maximum withdrawal amount is #{self.daily_withdrawal_limit}")

        self.daily_withdrawal += withdrawal_amount

    def verify_nin(self, nin_input):
        if not isinstance(nin_input, int):
            raise TypeError("NIN must be a number")

        if len(str(nin_input)) != 11:
            raise ValueError("NIN must be 11 digits")

        if self.nin is None:
            self.nin = nin_input

        if nin_input == self.nin:
            self.nin_verified = True
            self.daily_withdrawal_limit = 200000
        else:
            raise ValueError("NIN verification failed. Please check your NIN and try again.")
