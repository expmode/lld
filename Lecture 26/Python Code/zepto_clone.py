import math
from abc import ABC, abstractmethod
from typing import Generic, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class Pair(Generic[K, V]):
    def __init__(self, key: K, value: V) -> None:
        self.key = key
        self.value = value

    def get_key(self) -> K:
        return self.key

    def get_value(self) -> V:
        return self.value


class Product:
    def __init__(self, sku_id: int, name: str, price: float) -> None:
        self.sku = sku_id
        self.name = name
        self.price = price

    def get_sku(self) -> int:
        return self.sku

    def get_name(self) -> str:
        return self.name

    def get_price(self) -> float:
        return self.price


class ProductFactory:
    @staticmethod
    def create_product(sku: int) -> Product:
        if sku == 101:
            name = "Apple"
            price = 20.0
        elif sku == 102:
            name = "Banana"
            price = 10.0
        elif sku == 103:
            name = "Chocolate"
            price = 50.0
        elif sku == 201:
            name = "T-Shirt"
            price = 500.0
        elif sku == 202:
            name = "Jeans"
            price = 1000.0
        else:
            name = f"Item{sku}"
            price = 100.0
        return Product(sku, name, price)


class InventoryStore(ABC):
    @abstractmethod
    def add_product(self, prod: Product, qty: int) -> None:
        pass

    @abstractmethod
    def remove_product(self, sku: int, qty: int) -> None:
        pass

    @abstractmethod
    def check_stock(self, sku: int) -> int:
        pass

    @abstractmethod
    def list_available_products(self) -> list[Product]:
        pass


class DbInventoryStore(InventoryStore):
    def __init__(self) -> None:
        self.stock: dict[int, int] = {}
        self.products: dict[int, Product] = {}

    def add_product(self, prod: Product, qty: int) -> None:
        sku = prod.get_sku()
        if sku not in self.products:
            self.products[sku] = prod
        self.stock[sku] = self.stock.get(sku, 0) + qty

    def remove_product(self, sku: int, qty: int) -> None:
        if sku not in self.stock:
            return

        current_quantity = self.stock[sku]
        remaining_quantity = current_quantity - qty
        if remaining_quantity > 0:
            self.stock[sku] = remaining_quantity
        else:
            del self.stock[sku]
            del self.products[sku]

    def check_stock(self, sku: int) -> int:
        return self.stock.get(sku, 0)

    def list_available_products(self) -> list[Product]:
        available: list[Product] = []
        for sku, qty in self.stock.items():
            if qty > 0 and sku in self.products:
                available.append(self.products[sku])
        return available


class InventoryManager:
    def __init__(self, store: InventoryStore) -> None:
        self.store = store

    def add_stock(self, sku: int, qty: int) -> None:
        prod = ProductFactory.create_product(sku)
        self.store.add_product(prod, qty)
        print(f"[InventoryManager] Added SKU {sku} Qty {qty}")

    def remove_stock(self, sku: int, qty: int) -> None:
        self.store.remove_product(sku, qty)

    def check_stock(self, sku: int) -> int:
        return self.store.check_stock(sku)

    def get_available_products(self) -> list[Product]:
        return self.store.list_available_products()


class ReplenishStrategy(ABC):
    @abstractmethod
    def replenish(
        self, manager: InventoryManager, items_to_replenish: dict[int, int]
    ) -> None:
        pass


class ThresholdReplenishStrategy(ReplenishStrategy):
    def __init__(self, threshold: int) -> None:
        self.threshold = threshold

    def replenish(
        self, manager: InventoryManager, items_to_replenish: dict[int, int]
    ) -> None:
        print("[ThresholdReplenish] Checking threshold...")
        for sku, qty_to_add in items_to_replenish.items():
            current = manager.check_stock(sku)
            if current < self.threshold:
                manager.add_stock(sku, qty_to_add)
                print(f"  -> SKU {sku} was {current}, replenished by {qty_to_add}")


class WeeklyReplenishStrategy(ReplenishStrategy):
    def replenish(
        self, manager: InventoryManager, items_to_replenish: dict[int, int]
    ) -> None:
        print("[WeeklyReplenish] Weekly replenishment triggered for inventory.")


class DarkStore:
    def __init__(self, name: str, x_coord: float, y_coord: float) -> None:
        self.name = name
        self.x = x_coord
        self.y = y_coord
        self.inventory_manager = InventoryManager(DbInventoryStore())
        self.replenish_strategy: ReplenishStrategy | None = None

    def distance_to(self, ux: float, uy: float) -> float:
        return math.sqrt((self.x - ux) ** 2 + (self.y - uy) ** 2)

    def run_replenishment(self, items_to_replenish: dict[int, int]) -> None:
        if self.replenish_strategy is not None:
            self.replenish_strategy.replenish(self.inventory_manager, items_to_replenish)

    def get_all_products(self) -> list[Product]:
        return self.inventory_manager.get_available_products()

    def check_stock(self, sku: int) -> int:
        return self.inventory_manager.check_stock(sku)

    def remove_stock(self, sku: int, qty: int) -> None:
        self.inventory_manager.remove_stock(sku, qty)

    def add_stock(self, sku: int, qty: int) -> None:
        self.inventory_manager.add_stock(sku, qty)

    def set_replenish_strategy(self, strategy: ReplenishStrategy) -> None:
        self.replenish_strategy = strategy

    def get_name(self) -> str:
        return self.name

    def get_x_coordinate(self) -> float:
        return self.x

    def get_y_coordinate(self) -> float:
        return self.y

    def get_inventory_manager(self) -> InventoryManager:
        return self.inventory_manager


class DarkStoreManager:
    _instance: "DarkStoreManager | None" = None

    def __init__(self) -> None:
        self.dark_stores: list[DarkStore] = []

    @classmethod
    def get_instance(cls) -> "DarkStoreManager":
        if cls._instance is None:
            cls._instance = DarkStoreManager()
        return cls._instance

    def register_dark_store(self, dark_store: DarkStore) -> None:
        self.dark_stores.append(dark_store)

    def get_nearby_dark_stores(
        self, ux: float, uy: float, max_distance: float
    ) -> list[DarkStore]:
        dist_list: list[Pair[float, DarkStore]] = []
        for dark_store in self.dark_stores:
            distance = dark_store.distance_to(ux, uy)
            if distance <= max_distance:
                dist_list.append(Pair(distance, dark_store))
        dist_list.sort(key=lambda pair: pair.get_key())
        return [pair.get_value() for pair in dist_list]


class Cart:
    def __init__(self) -> None:
        self.items: list[Pair[Product, int]] = []

    def add_item(self, sku: int, qty: int) -> None:
        prod = ProductFactory.create_product(sku)
        self.items.append(Pair(prod, qty))
        print(f"[Cart] Added SKU {sku} ({prod.get_name()}) x{qty}")

    def get_total(self) -> float:
        return sum(item.get_key().get_price() * item.get_value() for item in self.items)

    def get_items(self) -> list[Pair[Product, int]]:
        return self.items


class User:
    def __init__(self, name: str, x_coord: float, y_coord: float) -> None:
        self.name = name
        self.x = x_coord
        self.y = y_coord
        self.cart = Cart()

    def get_cart(self) -> Cart:
        return self.cart


class DeliveryPartner:
    def __init__(self, name: str) -> None:
        self.name = name


class Order:
    next_id = 1

    def __init__(self, user: User) -> None:
        self.order_id = Order.next_id
        Order.next_id += 1
        self.user = user
        self.items: list[Pair[Product, int]] = []
        self.partners: list[DeliveryPartner] = []
        self.total_amount = 0.0


class OrderManager:
    _instance: "OrderManager | None" = None

    def __init__(self) -> None:
        self.orders: list[Order] = []

    @classmethod
    def get_instance(cls) -> "OrderManager":
        if cls._instance is None:
            cls._instance = OrderManager()
        return cls._instance

    def place_order(self, user: User, cart: Cart) -> None:
        print(f"\n[OrderManager] Placing Order for: {user.name}")

        requested_items = cart.get_items()
        max_dist = 5.0
        nearby_dark_stores = DarkStoreManager.get_instance().get_nearby_dark_stores(
            user.x, user.y, max_dist
        )

        if not nearby_dark_stores:
            print("  No dark stores within 5 KM. Cannot fulfill order.")
            return

        first_store = nearby_dark_stores[0]
        all_in_first = True
        for item in requested_items:
            sku = item.get_key().get_sku()
            qty = item.get_value()
            if first_store.check_stock(sku) < qty:
                all_in_first = False
                break

        order = Order(user)

        if all_in_first:
            print(f"  All items at: {first_store.get_name()}")

            for item in requested_items:
                sku = item.get_key().get_sku()
                qty = item.get_value()
                first_store.remove_stock(sku, qty)
                order.items.append(Pair(item.get_key(), qty))

            order.total_amount = cart.get_total()
            order.partners.append(DeliveryPartner("Partner1"))
            print("  Assigned Delivery Partner: Partner1")
        else:
            print("  Splitting order across stores...")
            all_items: dict[int, int] = {}
            for item in requested_items:
                all_items[item.get_key().get_sku()] = item.get_value()

            partner_id = 1
            for store in nearby_dark_stores:
                if not all_items:
                    break
                print(f"   Checking: {store.get_name()}")
                to_erase: list[int] = []
                for sku, qty_needed in list(all_items.items()):
                    available_qty = store.check_stock(sku)
                    if available_qty <= 0:
                        continue
                    taken_qty = min(available_qty, qty_needed)
                    store.remove_stock(sku, taken_qty)
                    print(f"     {store.get_name()} supplies SKU {sku} x{taken_qty}")
                    order.items.append(Pair(ProductFactory.create_product(sku), taken_qty))
                    if qty_needed > taken_qty:
                        all_items[sku] = qty_needed - taken_qty
                    else:
                        to_erase.append(sku)
                for sku in to_erase:
                    del all_items[sku]
                if to_erase:
                    partner_name = f"Partner{partner_id}"
                    partner_id += 1
                    order.partners.append(DeliveryPartner(partner_name))
                    print(f"     Assigned: {partner_name} for {store.get_name()}")
            if all_items:
                print("  Could not fulfill:")
                for sku, qty in all_items.items():
                    print(f"    SKU {sku} x{qty}")
            order.total_amount = sum(
                item.get_key().get_price() * item.get_value() for item in order.items
            )

        print(f"\n[OrderManager] Order #{order.order_id} Summary:")
        print(f"  User: {user.name}\n  Items:")
        for item in order.items:
            product = item.get_key()
            print(
                f"    SKU {product.get_sku()} ({product.get_name()}) x{item.get_value()}"
                f" @ ₹{product.get_price()}"
            )
        print(f"  Total: ₹{order.total_amount}\n  Partners:")
        for partner in order.partners:
            print(f"    {partner.name}")
        print()

        self.orders.append(order)

    def get_all_orders(self) -> list[Order]:
        return self.orders


class ZeptoHelper:
    @staticmethod
    def show_all_items(user: User) -> None:
        print(f"\n[Zepto] All Available products within 5 KM for {user.name}:")
        ds_manager = DarkStoreManager.get_instance()
        nearby_stores = ds_manager.get_nearby_dark_stores(user.x, user.y, 5.0)
        sku_to_price: dict[int, float] = {}
        sku_to_name: dict[int, str] = {}

        for dark_store in nearby_stores:
            for product in dark_store.get_all_products():
                sku = product.get_sku()
                if sku not in sku_to_price:
                    sku_to_price[sku] = product.get_price()
                    sku_to_name[sku] = product.get_name()

        for sku, price in sku_to_price.items():
            print(f"  SKU {sku} - {sku_to_name[sku]} @ ₹{price}")

    @staticmethod
    def initialize() -> None:
        ds_manager = DarkStoreManager.get_instance()

        dark_store_a = DarkStore("DarkStoreA", 0.0, 0.0)
        dark_store_a.set_replenish_strategy(ThresholdReplenishStrategy(3))
        print("\nAdding stocks in DarkStoreA....")
        dark_store_a.add_stock(101, 5)
        dark_store_a.add_stock(102, 2)

        dark_store_b = DarkStore("DarkStoreB", 4.0, 1.0)
        dark_store_b.set_replenish_strategy(ThresholdReplenishStrategy(3))
        print("\nAdding stocks in DarkStoreB....")
        dark_store_b.add_stock(101, 3)
        dark_store_b.add_stock(103, 10)

        dark_store_c = DarkStore("DarkStoreC", 2.0, 3.0)
        dark_store_c.set_replenish_strategy(ThresholdReplenishStrategy(3))
        print("\nAdding stocks in DarkStoreC....")
        dark_store_c.add_stock(102, 5)
        dark_store_c.add_stock(201, 7)

        ds_manager.register_dark_store(dark_store_a)
        ds_manager.register_dark_store(dark_store_b)
        ds_manager.register_dark_store(dark_store_c)


if __name__ == "__main__":
    ZeptoHelper.initialize()

    user = User("Aditya", 1.0, 1.0)
    print(f"\nUser with name {user.name} comes on platform")

    ZeptoHelper.show_all_items(user)

    print("\nAdding items to cart")
    cart = user.get_cart()
    cart.add_item(101, 4)
    cart.add_item(102, 3)
    cart.add_item(103, 2)

    OrderManager.get_instance().place_order(user, cart)

    print("\n=== Demo Complete ===")
