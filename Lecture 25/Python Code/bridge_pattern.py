from abc import ABC, abstractmethod


class Engine(ABC):
    @abstractmethod
    def start(self) -> None:
        pass


class PetrolEngine(Engine):
    def start(self) -> None:
        print("Petrol engine starting with ignition!")


class DieselEngine(Engine):
    def start(self) -> None:
        print("Diesel engine roaring to life!")


class ElectricEngine(Engine):
    def start(self) -> None:
        print("Electric engine powering up silently!")


class Car(ABC):
    def __init__(self, engine: Engine) -> None:
        self.engine = engine

    @abstractmethod
    def drive(self) -> None:
        pass


class Sedan(Car):
    def __init__(self, engine: Engine) -> None:
        super().__init__(engine)

    def drive(self) -> None:
        self.engine.start()
        print("Driving a Sedan on the highway.")


class SUV(Car):
    def __init__(self, engine: Engine) -> None:
        super().__init__(engine)

    def drive(self) -> None:
        self.engine.start()
        print("Driving an SUV off-road.")


if __name__ == "__main__":
    petrol_eng = PetrolEngine()
    diesel_eng = DieselEngine()
    electric_eng = ElectricEngine()

    my_sedan = Sedan(petrol_eng)
    my_suv = SUV(electric_eng)
    your_suv = SUV(diesel_eng)

    my_sedan.drive()
    my_suv.drive()
    your_suv.drive()
