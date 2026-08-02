from abc import ABC, abstractmethod


class UnsupportedOperationException(Exception):
    pass


class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass

    @abstractmethod
    def volume(self) -> float:
        pass


class Square(Shape):
    def __init__(self, s: float) -> None:
        self.side = s

    def area(self) -> float:
        return self.side * self.side

    def volume(self) -> float:
        raise UnsupportedOperationException("Volume not applicable for Square")


class Rectangle(Shape):
    def __init__(self, l: float, w: float) -> None:
        self.length = l
        self.width = w

    def area(self) -> float:
        return self.length * self.width

    def volume(self) -> float:
        raise UnsupportedOperationException("Volume not applicable for Rectangle")


class Cube(Shape):
    def __init__(self, s: float) -> None:
        self.side = s

    def area(self) -> float:
        return 6 * self.side * self.side

    def volume(self) -> float:
        return self.side * self.side * self.side


if __name__ == "__main__":
    square: Shape = Square(5)
    rectangle: Shape = Rectangle(4, 6)
    cube: Shape = Cube(3)

    print(f"Square Area: {square.area()}")
    print(f"Rectangle Area: {rectangle.area()}")
    print(f"Cube Area: {cube.area()}")
    print(f"Cube Volume: {cube.volume()}")

    try:
        print(f"Square Volume: {square.volume()}")
    except UnsupportedOperationException as e:
        print(f"Exception: {e}")
