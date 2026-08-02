from models.menu_item import MenuItem


class Restaurant:
    _next_restaurant_id = 0

    def __init__(self, name: str, location: str):
        self.name = name
        self.location = location
        Restaurant._next_restaurant_id += 1
        self.restaurant_id = Restaurant._next_restaurant_id
        self.menu: list[MenuItem] = []

    def add_menu_item(self, item: MenuItem) -> None:
        self.menu.append(item)

    def get_menu(self) -> list[MenuItem]:
        return self.menu
