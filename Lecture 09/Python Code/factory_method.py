from abc import ABC, abstractmethod


class Burger(ABC):
    @abstractmethod
    def prepare(self) -> None:
        pass


class BasicBurger(Burger):
    def prepare(self) -> None:
        print("Preparing Basic Burger with bun, patty, and ketchup!")


class StandardBurger(Burger):
    def prepare(self) -> None:
        print("Preparing Standard Burger with bun, patty, cheese, and lettuce!")


class PremiumBurger(Burger):
    def prepare(self) -> None:
        print(
            "Preparing Premium Burger with gourmet bun, premium patty, "
            "cheese, lettuce, and secret sauce!"
        )


class BasicWheatBurger(Burger):
    def prepare(self) -> None:
        print("Preparing Basic Wheat Burger with bun, patty, and ketchup!")


class StandardWheatBurger(Burger):
    def prepare(self) -> None:
        print("Preparing Standard Wheat Burger with bun, patty, cheese, and lettuce!")


class PremiumWheatBurger(Burger):
    def prepare(self) -> None:
        print(
            "Preparing Premium Wheat Burger with gourmet bun, premium patty, "
            "cheese, lettuce, and secret sauce!"
        )


class BurgerFactory(ABC):
    @abstractmethod
    def create_burger(self, type_: str) -> Burger | None:
        pass


class SinghBurger(BurgerFactory):
    def create_burger(self, type_: str) -> Burger | None:
        if type_.lower() == "basic":
            return BasicBurger()
        if type_.lower() == "standard":
            return StandardBurger()
        if type_.lower() == "premium":
            return PremiumBurger()
        print("Invalid burger type!")
        return None


class KingBurger(BurgerFactory):
    def create_burger(self, type_: str) -> Burger | None:
        if type_.lower() == "basic":
            return BasicWheatBurger()
        if type_.lower() == "standard":
            return StandardWheatBurger()
        if type_.lower() == "premium":
            return PremiumWheatBurger()
        print("Invalid burger type!")
        return None


if __name__ == "__main__":
    type_ = "basic"

    my_factory: BurgerFactory = SinghBurger()
    burger = my_factory.create_burger(type_)

    if burger is not None:
        burger.prepare()
