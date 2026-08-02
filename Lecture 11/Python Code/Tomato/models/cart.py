import sys

from models.menu_item import MenuItem
from models.restaurant import Restaurant


class Cart:
    def __init__(self):
        self.restaurant: Restaurant | None = None
        self.items: list[MenuItem] = []

    def add_item(self, item: MenuItem) -> None:
        if self.restaurant is None:
            print("Cart: Set a restaurant before adding items.", file=sys.stderr)
            return
        self.items.append(item)

    def get_total_cost(self) -> float:
        return sum(item.price for item in self.items)

    def is_empty(self) -> bool:
        return self.restaurant is None or len(self.items) == 0

    def clear(self) -> None:
        self.items.clear()
        self.restaurant = None

    def set_restaurant(self, restaurant: Restaurant) -> None:
        self.restaurant = restaurant

    def get_restaurant(self) -> Restaurant | None:
        return self.restaurant

    def get_items(self) -> list[MenuItem]:
        return self.items
