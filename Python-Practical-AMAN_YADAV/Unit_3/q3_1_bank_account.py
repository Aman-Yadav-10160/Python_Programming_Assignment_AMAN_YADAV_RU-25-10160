# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

import math


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0  # percent per year

    def __init__(self, account_number, holder, balance=0.0):
        self._account_number = account_number  # protected
        self.holder = holder
        self.__balance = balance               # private
        self.history = [f"Opened with {balance:.2f}"]
        BankAccount.total_accounts += 1

    def get_balance(self):
        return self.__balance

    @staticmethod
    def validate_account_number(number):
        return len(number) == 6 and number.isdigit()

    @staticmethod
    def check_amount(amount):
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Amount must be a positive number.")

    @classmethod
    def update_interest_rate(cls, rate):
        if not math.isfinite(rate) or rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    def deposit(self, amount):
        self.check_amount(amount)
        self.__balance += amount
        self.history.append(f"Deposit +{amount:.2f}")

    def withdraw(self, amount):
        self.check_amount(amount)
        if amount > self.__balance:
            raise ValueError("Insufficient funds (overdraft not allowed).")
        self.__balance -= amount
        self.history.append(f"Withdraw -{amount:.2f}")

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(f"Transferred {amount:.2f} to {other._account_number}")


accounts = {}


def find_account(prompt="Account number: "):
    number = input(prompt).strip()
    if number not in accounts:
        raise ValueError("Account not found.")
    return accounts[number]


while True:
    print("\n1. Create  2. Deposit  3. Withdraw  4. Transfer")
    print("5. Details  6. Set interest rate  0. Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "0":
            break
        elif choice == "1":
            number = input("New 6-digit account number: ").strip()
            if not BankAccount.validate_account_number(number):
                raise ValueError("Account number must be exactly 6 digits.")
            if number in accounts:
                raise ValueError("Account already exists.")
            holder = input("Holder name: ").strip()
            opening = float(input("Opening balance: "))
            if opening != 0:
                BankAccount.check_amount(opening)
            accounts[number] = BankAccount(number, holder, opening)
            print("Account created. Total accounts:", BankAccount.total_accounts)
        elif choice == "2":
            account = find_account()
            account.deposit(float(input("Amount: ")))
            print(f"Balance: {account.get_balance():.2f}")
        elif choice == "3":
            account = find_account()
            account.withdraw(float(input("Amount: ")))
            print(f"Balance: {account.get_balance():.2f}")
        elif choice == "4":
            source = find_account("From account: ")
            target = find_account("To account: ")
            source.transfer(target, float(input("Amount: ")))
            print("Transfer successful.")
        elif choice == "5":
            account = find_account()
            balance = account.get_balance()
            yearly = balance * BankAccount.interest_rate / 100
            print(f"Holder: {account.holder}\nBalance: {balance:.2f}")
            print(f"Yearly interest at {BankAccount.interest_rate}%: {yearly:.2f}")
            print("History:", *account.history, sep="\n  ")
        elif choice == "6":
            BankAccount.update_interest_rate(float(input("New rate (%): ")))
            print("Interest rate updated.")
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Error:", error)
