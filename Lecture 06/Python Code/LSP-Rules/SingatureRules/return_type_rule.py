class Animal:
    pass


class Dog(Animal):
    pass


class Parent:
    def get_animal(self) -> Animal:
        print("Parent : Returning Animal instance")
        return Animal()


class Child(Parent):
    def get_animal(self) -> Animal:
        print("Child : Returning Dog instance")
        return Dog()


class Client:
    def __init__(self, p: Parent) -> None:
        self.p = p

    def take_animal(self) -> None:
        self.p.get_animal()


if __name__ == "__main__":
    parent = Parent()
    child = Child()

    client = Client(child)
    client.take_animal()
