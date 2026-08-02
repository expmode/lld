from abc import ABC, abstractmethod


class UnsupportedOperationException(Exception):
    pass


class Account(ABC):
    @abstractmethod
    def deposit(self, amount: float) -> None:
        pass

    @abstractmethod
    def withdraw(self, amount: float) -> None:
        pass


class SavingAccount(Account):
    def __init__(self) -> None:
        self.balance = 0.0

    def deposit(self, amount: float) -> None:
        self.balance += amount
        print(f"Deposited: {amount} in Savings Account. New Balance: {self.balance}")

    def withdraw(self, amount: float) -> None:
        if self.balance >= amount:
            self.balance -= amount
            print(f"Withdrawn: {amount} from Savings Account. New Balance: {self.balance}")
        else:
            print("Insufficient funds in Savings Account!")


class CurrentAccount(Account):
    def __init__(self) -> None:
        self.balance = 0.0

    def deposit(self, amount: float) -> None:
        self.balance += amount
        print(f"Deposited: {amount} in Current Account. New Balance: {self.balance}")

    def withdraw(self, amount: float) -> None:
        if self.balance >= amount:
            self.balance -= amount
            print(f"Withdrawn: {amount} from Current Account. New Balance: {self.balance}")
        else:
            print("Insufficient funds in Current Account!")


class FixedTermAccount(Account):
    def __init__(self) -> None:
        self.balance = 0.0

    def deposit(self, amount: float) -> None:
        self.balance += amount
        print(f"Deposited: {amount} in Fixed Term Account. New Balance: {self.balance}")

    def withdraw(self, amount: float) -> None:
        raise UnsupportedOperationException("Withdrawal not allowed in Fixed Term Account!")


class BankClient:
    def __init__(self, accounts: list[Account]) -> None:
        self.accounts = accounts

    def process_transactions(self) -> None:
        for acc in self.accounts:
            acc.deposit(1000)

            if isinstance(acc, FixedTermAccount):
                print("Skipping withdrawal for Fixed Term Account.")
            else:
                try:
                    acc.withdraw(500)
                except UnsupportedOperationException as e:
                    print(f"Exception: {e}")


if __name__ == "__main__":
    accounts: list[Account] = [
        SavingAccount(),
        CurrentAccount(),
        FixedTermAccount(),
    ]

    client = BankClient(accounts)
    client.process_transactions()
