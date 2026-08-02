class RuntimeException(Exception):
    pass


class ArithmeticException(RuntimeException):
    pass


class Parent:
    def get_value(self) -> None:
        raise RuntimeException("Parent error")


class Child(Parent):
    def get_value(self) -> None:
        raise ArithmeticException("Child error")


class Client:
    def __init__(self, p: Parent) -> None:
        self.p = p

    def take_value(self) -> None:
        try:
            self.p.get_value()
        except RuntimeException as e:
            print(f"RuntimeException occurred: {e}")


if __name__ == "__main__":
    parent = Parent()
    child = Child()

    client = Client(parent)
    client.take_value()
