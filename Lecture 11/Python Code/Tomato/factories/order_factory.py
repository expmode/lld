from abc import ABC, abstractmethod

from models.cart import Cart
from models.menu_item import MenuItem
from models.order import Order
from models.restaurant import Restaurant
from models.user import User
from strategies.payment_strategy import PaymentStrategy


class OrderFactory(ABC):
    @abstractmethod
    def create_order(
        self,
        user: User,
        cart: Cart,
        restaurant: Restaurant,
        menu_items: list[MenuItem],
        payment_strategy: PaymentStrategy,
        total_cost: float,
        order_type: str,
    ) -> Order:
        pass
