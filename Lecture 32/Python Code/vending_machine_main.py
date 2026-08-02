from abc import ABC, abstractmethod


class VendingState(ABC):
    @abstractmethod
    def insert_coin(self, machine: "VendingMachine", coin: int) -> "VendingState":
        pass

    @abstractmethod
    def select_item(self, machine: "VendingMachine") -> "VendingState":
        pass

    @abstractmethod
    def dispense(self, machine: "VendingMachine") -> "VendingState":
        pass

    @abstractmethod
    def return_coin(self, machine: "VendingMachine") -> "VendingState":
        pass

    @abstractmethod
    def refill(self, machine: "VendingMachine", quantity: int) -> "VendingState":
        pass

    @abstractmethod
    def get_state_name(self) -> str:
        pass


class VendingMachine:
    def __init__(self, item_count: int, item_price: int) -> None:
        self.item_count = item_count
        self.item_price = item_price
        self.inserted_coins = 0

        self.no_coin_state = NoCoinState()
        self.has_coin_state = HasCoinState()
        self.dispense_state = DispenseState()
        self.sold_out_state = SoldOutState()

        if item_count > 0:
            self.current_state: VendingState = self.no_coin_state
        else:
            self.current_state = self.sold_out_state

    def insert_coin(self, coin: int) -> None:
        self.current_state = self.current_state.insert_coin(self, coin)

    def select_item(self) -> None:
        self.current_state = self.current_state.select_item(self)

    def dispense(self) -> None:
        self.current_state = self.current_state.dispense(self)

    def return_coin(self) -> None:
        self.current_state = self.current_state.return_coin(self)

    def refill(self, quantity: int) -> None:
        self.current_state = self.current_state.refill(self, quantity)

    def print_status(self) -> None:
        print("\n--- Vending Machine Status ---")
        print(f"Items remaining: {self.item_count}")
        print(f"Inserted coin: Rs {self.inserted_coins}")
        print(f"Current state: {self.current_state.get_state_name()}\n")

    def get_no_coin_state(self) -> VendingState:
        return self.no_coin_state

    def get_has_coin_state(self) -> VendingState:
        return self.has_coin_state

    def get_dispense_state(self) -> VendingState:
        return self.dispense_state

    def get_sold_out_state(self) -> VendingState:
        return self.sold_out_state

    def get_item_count(self) -> int:
        return self.item_count

    def decrement_item_count(self) -> None:
        self.item_count -= 1

    def increment_item_count(self, count: int | None = None) -> None:
        if count is None:
            self.item_count += 1
        else:
            self.item_count += count

    def get_inserted_coin(self) -> int:
        return self.inserted_coins

    def set_inserted_coin(self, coin: int) -> None:
        self.inserted_coins = coin

    def add_coin(self, coin: int) -> None:
        self.inserted_coins += coin

    def get_price(self) -> int:
        return self.item_price

    def set_price(self, item_price: int) -> None:
        self.item_price = item_price


class NoCoinState(VendingState):
    def insert_coin(self, machine: VendingMachine, coin: int) -> VendingState:
        machine.set_inserted_coin(coin)
        print(f"Coin inserted. Current balance: Rs {coin}")
        return machine.get_has_coin_state()

    def select_item(self, machine: VendingMachine) -> VendingState:
        print("Please insert coin first!")
        return machine.get_no_coin_state()

    def dispense(self, machine: VendingMachine) -> VendingState:
        print("Please insert coin and select item first!")
        return machine.get_no_coin_state()

    def return_coin(self, machine: VendingMachine) -> VendingState:
        print("No coin to return!")
        return machine.get_no_coin_state()

    def refill(self, machine: VendingMachine, quantity: int) -> VendingState:
        print("Items refilling")
        machine.increment_item_count(quantity)
        return machine.get_no_coin_state()

    def get_state_name(self) -> str:
        return "NO_COIN"


class HasCoinState(VendingState):
    def insert_coin(self, machine: VendingMachine, coin: int) -> VendingState:
        machine.add_coin(coin)
        print(
            f"Additional coin inserted. Current balance: Rs {machine.get_inserted_coin()}"
        )
        return machine.get_has_coin_state()

    def select_item(self, machine: VendingMachine) -> VendingState:
        if machine.get_inserted_coin() >= machine.get_price():
            print("Item selected. Dispensing...")

            change = machine.get_inserted_coin() - machine.get_price()
            if change > 0:
                print(f"Change returned: Rs {change}")
            machine.set_inserted_coin(0)

            return machine.get_dispense_state()
        needed = machine.get_price() - machine.get_inserted_coin()
        print(f"Insufficient funds. Need Rs {needed} more.")
        return machine.get_has_coin_state()

    def dispense(self, machine: VendingMachine) -> VendingState:
        print("Please select an item first!")
        return machine.get_has_coin_state()

    def return_coin(self, machine: VendingMachine) -> VendingState:
        print(f"Coin returned: Rs {machine.get_inserted_coin()}")
        machine.set_inserted_coin(0)
        return machine.get_no_coin_state()

    def refill(self, machine: VendingMachine, quantity: int) -> VendingState:
        print("Can't refil in this state")
        return machine.get_has_coin_state()

    def get_state_name(self) -> str:
        return "HAS_COIN"


class DispenseState(VendingState):
    def insert_coin(self, machine: VendingMachine, coin: int) -> VendingState:
        print(f"Please wait, already dispensing item. Coin returned: Rs {coin}")
        return machine.get_dispense_state()

    def select_item(self, machine: VendingMachine) -> VendingState:
        print("Already dispensing item. Please wait.")
        return machine.get_dispense_state()

    def dispense(self, machine: VendingMachine) -> VendingState:
        print("Item dispensed!")
        machine.decrement_item_count()

        if machine.get_item_count() > 0:
            return machine.get_no_coin_state()
        print("Machine is now sold out!")
        return machine.get_sold_out_state()

    def return_coin(self, machine: VendingMachine) -> VendingState:
        print("Cannot return coin while dispensing item!")
        return machine.get_dispense_state()

    def refill(self, machine: VendingMachine, quantity: int) -> VendingState:
        print("Can't refil in this state")
        return machine.get_dispense_state()

    def get_state_name(self) -> str:
        return "DISPENSING"


class SoldOutState(VendingState):
    def insert_coin(self, machine: VendingMachine, coin: int) -> VendingState:
        print(f"Machine is sold out. Coin returned: Rs {coin}")
        return machine.get_sold_out_state()

    def select_item(self, machine: VendingMachine) -> VendingState:
        print("Machine is sold out!")
        return machine.get_sold_out_state()

    def dispense(self, machine: VendingMachine) -> VendingState:
        print("Machine is sold out!")
        return machine.get_sold_out_state()

    def return_coin(self, machine: VendingMachine) -> VendingState:
        print("Machine is sold out. No coin inserted.")
        return machine.get_sold_out_state()

    def refill(self, machine: VendingMachine, quantity: int) -> VendingState:
        print("Items refilling")
        machine.increment_item_count(quantity)
        return machine.get_no_coin_state()

    def get_state_name(self) -> str:
        return "SOLD_OUT"


if __name__ == "__main__":
    print("=== Water Bottle VENDING MACHINE ===")

    item_count = 2
    item_price = 20

    machine = VendingMachine(item_count, item_price)
    machine.print_status()

    print("1. Trying to select item without coin:")
    machine.select_item()
    machine.print_status()

    print("2. Inserting coin:")
    machine.insert_coin(10)
    machine.print_status()

    print("3. Selecting item with insufficient funds:")
    machine.select_item()
    machine.print_status()

    print("4. Adding more coins:")
    machine.insert_coin(10)
    machine.print_status()

    print("5. Selecting item Now")
    machine.select_item()
    machine.print_status()

    print("6. Dispensing item:")
    machine.dispense()
    machine.print_status()

    print("7. Buying last item:")
    machine.insert_coin(20)
    machine.select_item()
    machine.dispense()
    machine.print_status()

    print("8. Trying to use sold out machine:")
    machine.insert_coin(5)

    print("9. Trying to use sold out machine:")
    machine.refill(2)
    machine.print_status()
