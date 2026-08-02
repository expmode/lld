from abc import ABC, abstractmethod
from enum import Enum, auto


class SplitType(Enum):
    EQUAL = auto()
    EXACT = auto()
    PERCENTAGE = auto()


class Split:
    def __init__(self, user_id: str, amount: float) -> None:
        self.user_id = user_id
        self.amount = amount


class Observer(ABC):
    @abstractmethod
    def update(self, message: str) -> None:
        pass


class SplitStrategy(ABC):
    @abstractmethod
    def calculate_split(
        self, total_amount: float, user_ids: list[str], values: list[float]
    ) -> list[Split]:
        pass


class EqualSplit(SplitStrategy):
    def calculate_split(
        self, total_amount: float, user_ids: list[str], values: list[float]
    ) -> list[Split]:
        splits: list[Split] = []
        amount_per_user = total_amount / len(user_ids)

        for user_id in user_ids:
            splits.append(Split(user_id, amount_per_user))
        return splits


class ExactSplit(SplitStrategy):
    def calculate_split(
        self, total_amount: float, user_ids: list[str], values: list[float]
    ) -> list[Split]:
        splits: list[Split] = []

        for i in range(len(user_ids)):
            splits.append(Split(user_ids[i], values[i]))
        return splits


class PercentageSplit(SplitStrategy):
    def calculate_split(
        self, total_amount: float, user_ids: list[str], values: list[float]
    ) -> list[Split]:
        splits: list[Split] = []

        for i in range(len(user_ids)):
            amount = (total_amount * values[i]) / 100.0
            splits.append(Split(user_ids[i], amount))
        return splits


class SplitFactory:
    @staticmethod
    def get_split_strategy(split_type: SplitType) -> SplitStrategy:
        match split_type:
            case SplitType.EQUAL:
                return EqualSplit()
            case SplitType.EXACT:
                return ExactSplit()
            case SplitType.PERCENTAGE:
                return PercentageSplit()
            case _ as unreachable:
                raise AssertionError(f"Unhandled split type: {unreachable}")


class User(Observer):
    next_user_id = 0

    def __init__(self, name: str, email: str) -> None:
        User.next_user_id += 1
        self.user_id = f"user{User.next_user_id}"
        self.name = name
        self.email = email
        self.balances: dict[str, float] = {}

    def update(self, message: str) -> None:
        print(f"[NOTIFICATION to {self.name}]: {message}")

    def update_balance(self, other_user_id: str, amount: float) -> None:
        self.balances[other_user_id] = self.balances.get(other_user_id, 0.0) + amount

        if abs(self.balances[other_user_id]) < 0.01:
            del self.balances[other_user_id]

    def get_total_owed(self) -> float:
        total = 0.0
        for balance in self.balances.values():
            if balance < 0:
                total += abs(balance)
        return total

    def get_total_owing(self) -> float:
        total = 0.0
        for balance in self.balances.values():
            if balance > 0:
                total += balance
        return total


class Expense:
    next_expense_id = 0

    def __init__(
        self,
        desc: str,
        amount: float,
        paid_by: str,
        splits: list[Split],
        group: str = "",
    ) -> None:
        Expense.next_expense_id += 1
        self.expense_id = f"expense{Expense.next_expense_id}"
        self.description = desc
        self.total_amount = amount
        self.paid_by_user_id = paid_by
        self.splits = splits
        self.group_id = group


def _format_decimal(value: float) -> str:
    formatted = f"{value:.2f}"
    if "." in formatted:
        formatted = formatted.rstrip("0").rstrip(".")
    return formatted


class DebtSimplifier:
    @staticmethod
    def simplify_debts(
        group_balances: dict[str, dict[str, float]],
    ) -> dict[str, dict[str, float]]:
        net_amounts: dict[str, float] = {}

        for user_id in group_balances:
            net_amounts[user_id] = 0.0

        for creditor_id, balances in group_balances.items():
            for debtor_id, amount in balances.items():
                if amount > 0:
                    net_amounts[creditor_id] = net_amounts[creditor_id] + amount
                    net_amounts[debtor_id] = net_amounts[debtor_id] - amount

        creditors: list[list] = []
        debtors: list[list] = []

        for user_id, net in net_amounts.items():
            if net > 0.01:
                creditors.append([user_id, net])
            elif net < -0.01:
                debtors.append([user_id, -net])

        creditors.sort(key=lambda entry: entry[1], reverse=True)
        debtors.sort(key=lambda entry: entry[1], reverse=True)

        simplified_balances: dict[str, dict[str, float]] = {
            user_id: {} for user_id in group_balances
        }

        i = 0
        j = 0
        while i < len(creditors) and j < len(debtors):
            creditor_id = creditors[i][0]
            debtor_id = debtors[j][0]
            creditor_amount = creditors[i][1]
            debtor_amount = debtors[j][1]

            settle_amount = min(creditor_amount, debtor_amount)

            simplified_balances[creditor_id][debtor_id] = settle_amount
            simplified_balances[debtor_id][creditor_id] = -settle_amount

            creditors[i][1] -= settle_amount
            debtors[j][1] -= settle_amount

            if creditors[i][1] < 0.01:
                i += 1
            if debtors[j][1] < 0.01:
                j += 1

        return simplified_balances


class Group:
    next_group_id = 0

    def __init__(self, name: str) -> None:
        Group.next_group_id += 1
        self.group_id = f"group{Group.next_group_id}"
        self.name = name
        self.members: list[User] = []
        self.group_expenses: dict[str, Expense] = {}
        self.group_balances: dict[str, dict[str, float]] = {}

    def _get_user_by_user_id(self, user_id: str) -> User | None:
        for member in self.members:
            if member.user_id == user_id:
                return member
        return None

    def add_member(self, user: User) -> None:
        self.members.append(user)
        self.group_balances[user.user_id] = {}
        print(f"{user.name} added to group {self.name}")

    def remove_member(self, user_id: str) -> bool:
        if not self.can_user_leave_group(user_id):
            print("\nUser not allowed to leave group without clearing expenses")
            return False

        self.members = [user for user in self.members if user.user_id != user_id]
        del self.group_balances[user_id]

        for member_balance in self.group_balances.values():
            member_balance.pop(user_id, None)
        return True

    def notify_members(self, message: str) -> None:
        for observer in self.members:
            observer.update(message)

    def is_member(self, user_id: str) -> bool:
        return user_id in self.group_balances

    def update_group_balance(self, from_user_id: str, to_user_id: str, amount: float) -> None:
        self.group_balances[from_user_id][to_user_id] = (
            self.group_balances[from_user_id].get(to_user_id, 0.0) + amount
        )
        self.group_balances[to_user_id][from_user_id] = (
            self.group_balances[to_user_id].get(from_user_id, 0.0) - amount
        )

        if abs(self.group_balances[from_user_id].get(to_user_id, 0.0)) < 0.01:
            self.group_balances[from_user_id].pop(to_user_id, None)
        if abs(self.group_balances[to_user_id].get(from_user_id, 0.0)) < 0.01:
            self.group_balances[to_user_id].pop(from_user_id, None)

    def can_user_leave_group(self, user_id: str) -> bool:
        if not self.is_member(user_id):
            raise RuntimeError("user is not a part of this group")

        user_balance_sheet = self.group_balances[user_id]
        for balance in user_balance_sheet.values():
            if abs(balance) > 0.01:
                return False
        return True

    def get_user_group_balances(self, user_id: str) -> dict[str, float]:
        if not self.is_member(user_id):
            raise RuntimeError("user is not a part of this group")
        return self.group_balances[user_id]

    def add_expense(
        self,
        description: str,
        amount: float,
        paid_by_user_id: str,
        involved_users: list[str],
        split_type: SplitType,
        split_values: list[float] | None = None,
    ) -> bool:
        if split_values is None:
            split_values = []

        if not self.is_member(paid_by_user_id):
            raise RuntimeError("user is not a part of this group")

        for user_id in involved_users:
            if not self.is_member(user_id):
                raise RuntimeError("involvedUsers are not a part of this group")

        splits = SplitFactory.get_split_strategy(split_type).calculate_split(
            amount, involved_users, split_values
        )

        expense = Expense(description, amount, paid_by_user_id, splits, self.group_id)
        self.group_expenses[expense.expense_id] = expense

        for split in splits:
            if split.user_id != paid_by_user_id:
                self.update_group_balance(paid_by_user_id, split.user_id, split.amount)

        print("\n=========== Sending Notifications ====================")
        paid_by_user = self._get_user_by_user_id(paid_by_user_id)
        paid_by_name = paid_by_user.name if paid_by_user else paid_by_user_id
        self.notify_members(f"New expense added: {description} (Rs {amount})")

        print("\n=========== Expense Message ====================")
        print(
            f"Expense added to {self.name}: {description} (Rs {amount}) "
            f"paid by {paid_by_name} and involved people are : "
        )
        if split_values:
            for i in range(len(split_values)):
                involved_user = self._get_user_by_user_id(involved_users[i])
                involved_name = involved_user.name if involved_user else involved_users[i]
                print(f"{involved_name} : {split_values[i]}")
        else:
            for user_id in involved_users:
                involved_user = self._get_user_by_user_id(user_id)
                involved_name = involved_user.name if involved_user else user_id
                print(f"{involved_name}, ", end="")
            print("\nWill be Paid Equally")

        return True

    def settle_payment(self, from_user_id: str, to_user_id: str, amount: float) -> bool:
        if not self.is_member(from_user_id) or not self.is_member(to_user_id):
            print("user is not a part of this group")
            return False

        self.update_group_balance(from_user_id, to_user_id, amount)

        from_user = self._get_user_by_user_id(from_user_id)
        to_user = self._get_user_by_user_id(to_user_id)
        from_name = from_user.name if from_user else from_user_id
        to_name = to_user.name if to_user else to_user_id

        self.notify_members(f"Settlement: {from_name} paid {to_name} Rs {amount}")

        print(
            f"Settlement in {self.name}: {from_name} settled Rs {amount} with {to_name}"
        )
        return True

    def show_group_balances(self) -> None:
        print(f"\n=== Group Balances for {self.name} ===")

        for member_id, user_balances in self.group_balances.items():
            member = self._get_user_by_user_id(member_id)
            member_name = member.name if member else member_id

            print(f"{member_name}'s balances in group:")

            if not user_balances:
                print("  No outstanding balances")
            else:
                for other_member_user_id, balance in user_balances.items():
                    other_user = self._get_user_by_user_id(other_member_user_id)
                    other_name = other_user.name if other_user else other_member_user_id

                    if balance > 0:
                        print(f"  {other_name} owes: Rs {_format_decimal(balance)}")
                    else:
                        print(f"  Owes {other_name}: Rs {_format_decimal(abs(balance))}")

    def simplify_group_debts(self) -> None:
        self.group_balances = DebtSimplifier.simplify_debts(self.group_balances)
        print(f"\nDebts have been simplified for group: {self.name}")


class Splitwise:
    _instance: "Splitwise | None" = None

    def __init__(self) -> None:
        self.users: dict[str, User] = {}
        self.groups: dict[str, Group] = {}
        self.expenses: dict[str, Expense] = {}

    @classmethod
    def get_instance(cls) -> "Splitwise":
        if cls._instance is None:
            cls._instance = Splitwise()
        return cls._instance

    def create_user(self, name: str, email: str) -> User:
        user = User(name, email)
        self.users[user.user_id] = user
        print(f"User created: {name} (ID: {user.user_id})")
        return user

    def get_user(self, user_id: str) -> User | None:
        return self.users.get(user_id)

    def create_group(self, name: str) -> Group:
        group = Group(name)
        self.groups[group.group_id] = group
        print(f"Group created: {name} (ID: {group.group_id})")
        return group

    def get_group(self, group_id: str) -> Group | None:
        return self.groups.get(group_id)

    def add_user_to_group(self, user_id: str, group_id: str) -> None:
        user = self.get_user(user_id)
        group = self.get_group(group_id)

        if user is not None and group is not None:
            group.add_member(user)

    def remove_user_from_group(self, user_id: str, group_id: str) -> bool:
        group = self.get_group(group_id)

        if group is None:
            print("Group not found!")
            return False

        user = self.get_user(user_id)
        if user is None:
            print("User not found!")
            return False

        user_removed = group.remove_member(user_id)

        if user_removed:
            print(f"{user.name} successfully left {group.name}")
        return user_removed

    def add_expense_to_group(
        self,
        group_id: str,
        description: str,
        amount: float,
        paid_by_user_id: str,
        involved_users: list[str],
        split_type: SplitType,
        split_values: list[float] | None = None,
    ) -> None:
        if split_values is None:
            split_values = []

        group = self.get_group(group_id)
        if group is None:
            print("Group not found!")
            return

        group.add_expense(
            description, amount, paid_by_user_id, involved_users, split_type, split_values
        )

    def settle_payment_in_group(
        self, group_id: str, from_user_id: str, to_user_id: str, amount: float
    ) -> None:
        group = self.get_group(group_id)
        if group is None:
            print("Group not found!")
            return

        group.settle_payment(from_user_id, to_user_id, amount)

    def settle_individual_payment(
        self, from_user_id: str, to_user_id: str, amount: float
    ) -> None:
        from_user = self.get_user(from_user_id)
        to_user = self.get_user(to_user_id)

        if from_user is not None and to_user is not None:
            from_user.update_balance(to_user_id, amount)
            to_user.update_balance(from_user_id, -amount)

            print(f"{from_user.name} settled Rs{amount} with {to_user.name}")

    def add_individual_expense(
        self,
        description: str,
        amount: float,
        paid_by_user_id: str,
        to_user_id: str,
        split_type: SplitType,
        split_values: list[float] | None = None,
    ) -> None:
        if split_values is None:
            split_values = []

        strategy = SplitFactory.get_split_strategy(split_type)
        splits = strategy.calculate_split(amount, [paid_by_user_id, to_user_id], split_values)

        expense = Expense(description, amount, paid_by_user_id, splits)
        self.expenses[expense.expense_id] = expense

        paid_by_user = self.get_user(paid_by_user_id)
        to_user = self.get_user(to_user_id)

        if paid_by_user is not None and to_user is not None:
            paid_by_user.update_balance(to_user_id, amount)
            to_user.update_balance(paid_by_user_id, -amount)

            print(
                f"Individual expense added: {description} (Rs {amount}) "
                f"paid by {paid_by_user.name} for {to_user.name}"
            )

    def show_user_balance(self, user_id: str) -> None:
        user = self.get_user(user_id)
        if user is None:
            return

        print(f"\n=========== Balance for {user.name} ====================")
        print(f"Total you owe: Rs {_format_decimal(user.get_total_owed())}")
        print(f"Total others owe you: Rs {_format_decimal(user.get_total_owing())}")

        print("Detailed balances:")
        for other_user_id, balance in user.balances.items():
            other_user = self.get_user(other_user_id)
            if other_user is not None:
                if balance > 0:
                    print(f"  {other_user.name} owes you: Rs{balance}")
                else:
                    print(f"  You owe {other_user.name}: Rs{abs(balance)}")

    def show_group_balances(self, group_id: str) -> None:
        group = self.get_group(group_id)
        if group is None:
            return
        group.show_group_balances()

    def simplify_group_debts(self, group_id: str) -> None:
        group = self.get_group(group_id)
        if group is None:
            return
        group.simplify_group_debts()


if __name__ == "__main__":
    manager = Splitwise.get_instance()

    print("\n=========== Creating Users ====================")
    user1 = manager.create_user("Aditya", "aditya@gmail.com")
    user2 = manager.create_user("Rohit", "rohit@gmail.com")
    user3 = manager.create_user("Manish", "manish@gmail.com")
    user4 = manager.create_user("Saurav", "saurav@gmail.com")

    print("\n=========== Creating Group and Adding Members ====================")
    hostel_group = manager.create_group("Hostel Expenses")
    manager.add_user_to_group(user1.user_id, hostel_group.group_id)
    manager.add_user_to_group(user2.user_id, hostel_group.group_id)
    manager.add_user_to_group(user3.user_id, hostel_group.group_id)
    manager.add_user_to_group(user4.user_id, hostel_group.group_id)

    print("\n=========== Adding Expenses in group ====================")
    group_members = [user1.user_id, user2.user_id, user3.user_id, user4.user_id]
    manager.add_expense_to_group(
        hostel_group.group_id, "Lunch", 800.0, user1.user_id, group_members, SplitType.EQUAL
    )

    dinner_members = [user1.user_id, user3.user_id, user4.user_id]
    dinner_amounts = [200.0, 300.0, 200.0]
    manager.add_expense_to_group(
        hostel_group.group_id,
        "Dinner",
        700.0,
        user3.user_id,
        dinner_members,
        SplitType.EXACT,
        dinner_amounts,
    )

    print("\n=========== printing Group-Specific Balances ====================")
    manager.show_group_balances(hostel_group.group_id)

    print("\n=========== Debt Simplification ====================")
    manager.simplify_group_debts(hostel_group.group_id)

    print("\n=========== printing Group-Specific Balances ====================")
    manager.show_group_balances(hostel_group.group_id)

    print("\n=========== Adding Individual Expense ====================")
    manager.add_individual_expense("Coffee", 40.0, user2.user_id, user4.user_id, SplitType.EQUAL)

    print("\n=========== printing User Balances ====================")
    manager.show_user_balance(user1.user_id)
    manager.show_user_balance(user2.user_id)
    manager.show_user_balance(user3.user_id)
    manager.show_user_balance(user4.user_id)

    print("\n==========Attempting to remove Rohit from group==========")
    manager.remove_user_from_group(user2.user_id, hostel_group.group_id)

    print("\n======== Making Settlement to Clear Rohit's Debt ==========")
    manager.settle_payment_in_group(hostel_group.group_id, user2.user_id, user3.user_id, 200.0)

    print("\n======== Attempting to Remove Rohit Again ==========")
    manager.remove_user_from_group(user2.user_id, hostel_group.group_id)

    print("\n=========== Updated Group Balances ====================")
    manager.show_group_balances(hostel_group.group_id)
