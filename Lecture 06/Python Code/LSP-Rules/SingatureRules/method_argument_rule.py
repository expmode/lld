class Parent:
    def print(self, msg: str) -> None:
        print(f"Parent: {msg}")


class Child(Parent):
    def print(self, msg: str) -> None:
        print(f"Child: {msg}")


class Client:
    def __init__(self, p: Parent) -> None:
        self.p = p

    def print_msg(self) -> None:
        self.p.print("Hello")


if __name__ == "__main__":
    parent = Parent()
    child = Child()

    client = Client(parent)
    client.print_msg()
