from models.order import Order


class OrderManager:
    _instance = None

    def __init__(self):
        self.orders: list[Order] = []

    @classmethod
    def get_instance(cls) -> "OrderManager":
        if cls._instance is None:
            cls._instance = OrderManager()
        return cls._instance

    def add_order(self, order: Order) -> None:
        self.orders.append(order)

    def list_orders(self) -> None:
        print("\n--- All Orders ---")
        for order in self.orders:
            print(
                f"{order.get_type()} order for {order.get_user().get_name()}"
                f" | Total: ₹{order.get_total()}"
                f" | At: {order.get_scheduled()}"
            )
