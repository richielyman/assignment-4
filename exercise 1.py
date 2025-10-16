class BankAccount:
    def __init__(self, initial_balance=0):
        self.__balance = initial_balance  # private attribute

    def deposit(self, amount):
        """Add money to the account."""
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: ${amount}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        """Withdraw money from the account if sufficient balance exists."""
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient funds.")
        else:
            self.__balance -= amount
            print(f"Withdrew: ${amount}")

    def check_balance(self):
        """Return the current balance."""
        print(f"Current balance: ${self.__balance}")
        return self.__balance


# Example usage:
account = BankAccount(100)
account.deposit(50)
account.withdraw(30)
account.check_balance()