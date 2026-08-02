class SportsCar:
    def __init__(self, brand: str, model: str) -> None:
        self.__brand = brand
        self.__model = model
        self.__is_engine_on = False
        self.__current_speed = 0
        self.__current_gear = 0
        self.__tyre_company: str | None = None

    def get_speed(self) -> int:
        return self.__current_speed

    def get_tyre_company(self) -> str | None:
        return self.__tyre_company

    def set_tyre_company(self, tyre_company: str) -> None:
        self.__tyre_company = tyre_company

    def start_engine(self) -> None:
        self.__is_engine_on = True
        print(f"{self.__brand} {self.__model} : Engine starts with a roar!")

    def shift_gear(self, gear: int) -> None:
        self.__current_gear = gear
        print(f"{self.__brand} {self.__model} : Shifted to gear {self.__current_gear}")

    def accelerate(self) -> None:
        if not self.__is_engine_on:
            print(f"{self.__brand} {self.__model} : Engine is off! Cannot accelerate.")
            return
        self.__current_speed += 20
        print(f"{self.__brand} {self.__model} : Accelerating to {self.__current_speed} km/h")

    def brake(self) -> None:
        self.__current_speed -= 20
        if self.__current_speed < 0:
            self.__current_speed = 0
        print(f"{self.__brand} {self.__model} : Braking! Speed is now {self.__current_speed} km/h")

    def stop_engine(self) -> None:
        self.__is_engine_on = False
        self.__current_gear = 0
        self.__current_speed = 0
        print(f"{self.__brand} {self.__model} : Engine turned off.")


if __name__ == "__main__":
    my_sports_car = SportsCar("Ford", "Mustang")

    my_sports_car.start_engine()
    my_sports_car.shift_gear(1)
    my_sports_car.accelerate()
    my_sports_car.shift_gear(2)
    my_sports_car.accelerate()
    my_sports_car.brake()
    my_sports_car.stop_engine()

    print(f"Current Speed of My Sports Car is {my_sports_car.get_speed()}")
