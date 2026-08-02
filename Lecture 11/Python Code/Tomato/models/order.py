from abc import ABC, abstractmethod

from models.menu_item import MenuItem
from models.restaurant import Restaurant
from models.user import User
from strategies.payment_strategy import PaymentStrategy


class Order(ABC):
    _next_order_id = 0

    def __init__(self):
        self.user: User | None = None
        self.restaurant: Restaurant | None = None
        self.items: list[MenuItem] | None = None
        self.payment_strategy: PaymentStrategy | None = None
        self.total = 0.0
        self.scheduled = ""
        Order._next_order_id += 1
        self.order_id = Order._next_order_id

    def process_payment(self) -> bool:
        if self.payment_strategy is not None:
            self.payment_strategy.pay(self.total)
            return True
        print("Please choose a payment mode first")
        return False

    @abstractmethod
    def get_type(self) -> str:
        pass

    def get_order_id(self) -> int:
        return self.order_id

    def set_user(self, user: User) -> None:
        self.user = user

    def get_user(self) -> User | None:
        return self.user

    def set_restaurant(self, restaurant: Restaurant) -> None:
        self.restaurant = restaurant

    def get_restaurant(self) -> Restaurant | None:
        return self.restaurant

    def set_items(self, items: list[MenuItem]) -> None:
        self.items = items
        self.total = sum(item.price for item in items)

    def get_items(self) -> list[MenuItem] | None:
        return self.items

    def set_payment_strategy(self, payment_strategy: PaymentStrategy) -> None:
        self.payment_strategy = payment_strategy

    def set_scheduled(self, scheduled: str) -> None:
        self.scheduled = scheduled

    def get_scheduled(self) -> str:
        return self.scheduled

    def get_total(self) -> float:
        return self.total

    def set_total(self, total: float) -> None:
        self.total = total
