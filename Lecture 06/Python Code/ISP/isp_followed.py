from abc import ABC, abstractmethod


class TwoDimensionalShape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass


class ThreeDimensionalShape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass

    @abstractmethod
    def volume(self) -> float:
        pass


class Square(TwoDimensionalShape):
    def __init__(self, s: float) -> None:
        self.side = s

    def area(self) -> float:
        return self.side * self.side


class Rectangle(TwoDimensionalShape):
    def __init__(self, l: float, w: float) -> None:
        self.length = l
        self.width = w

    def area(self) -> float:
        return self.length * self.width


class Cube(ThreeDimensionalShape):
    def __init__(self, s: float) -> None:
        self.side = s

    def area(self) -> float:
        return 6 * self.side * self.side

    def volume(self) -> float:
        return self.side * self.side * self.side


if __name__ == "__main__":
    square: TwoDimensionalShape = Square(5)
    rectangle: TwoDimensionalShape = Rectangle(4, 6)
    cube: ThreeDimensionalShape = Cube(3)

    print(f"Square Area: {square.area()}")
    print(f"Rectangle Area: {rectangle.area()}")
    print(f"Cube Area: {cube.area()}")
    print(f"Cube Volume: {cube.volume()}")
