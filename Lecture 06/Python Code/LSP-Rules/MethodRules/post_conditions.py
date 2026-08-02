class Car:
    def __init__(self) -> None:
        self.speed = 0

    def accelerate(self) -> None:
        print("Accelerating")
        self.speed += 20

    def brake(self) -> None:
        print("Applying brakes")
        self.speed -= 20


class HybridCar(Car):
    def __init__(self) -> None:
        super().__init__()
        self.charge = 0

    def brake(self) -> None:
        print("Applying brakes")
        self.speed -= 20
        self.charge += 10


if __name__ == "__main__":
    hybrid_car: Car = HybridCar()
    hybrid_car.brake()
