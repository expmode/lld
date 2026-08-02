class BankAccount:
    def __init__(self, b: float) -> None:
        if b < 0:
            raise ValueError("Balance can't be negative")
        self.balance = b

    def withdraw(self, amount: float) -> None:
        if self.balance - amount < 0:
            raise RuntimeError("Insufficient funds")
        self.balance -= amount
        print(f"Amount withdrawn. Remaining balance is {self.balance}")


class FixedDepositAccount(BankAccount):
    def withdraw(self, amount: float) -> None:
        raise RuntimeError("Withdraw not allowed in Fixed Deposit")


if __name__ == "__main__":
    bank_account = BankAccount(100)
    bank_account.withdraw(100)
