class Product:
    def __init__(self, name: str, price: float) -> None:
        self.name = name
        self.price = price


class ShoppingCart:
    def __init__(self) -> None:
        self.products: list[Product] = []

    def add_product(self, p: Product) -> None:
        self.products.append(p)

    def get_products(self) -> list[Product]:
        return self.products

    def calculate_total(self) -> float:
        total = 0.0
        for p in self.products:
            total += p.price
        return total

    def print_invoice(self) -> None:
        print("Shopping Cart Invoice:")
        for p in self.products:
            print(f"{p.name} - Rs {p.price}")
        print(f"Total: Rs {self.calculate_total()}")

    def save_to_database(self) -> None:
        print("Saving shopping cart to database...")


if __name__ == "__main__":
    cart = ShoppingCart()

    cart.add_product(Product("Laptop", 50000))
    cart.add_product(Product("Mouse", 2000))

    cart.print_invoice()
    cart.save_to_database()
