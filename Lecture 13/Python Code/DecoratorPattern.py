from abc import ABC, abstractmethod


class Character(ABC):
    @abstractmethod
    def get_abilities(self) -> str:
        pass


class Mario(Character):
    def get_abilities(self) -> str:
        return "Mario"


class CharacterDecorator(Character, ABC):
    def __init__(self, character: Character):
        self.character = character


class HeightUp(CharacterDecorator):
    def get_abilities(self) -> str:
        return self.character.get_abilities() + " with HeightUp"


class GunPowerUp(CharacterDecorator):
    def get_abilities(self) -> str:
        return self.character.get_abilities() + " with Gun"


class StarPowerUp(CharacterDecorator):
    def get_abilities(self) -> str:
        return self.character.get_abilities() + " with Star Power (Limited Time)"


def main() -> None:
    mario: Character = Mario()
    print("Basic Character: " + mario.get_abilities())

    mario = HeightUp(mario)
    print("After HeightUp: " + mario.get_abilities())

    mario = GunPowerUp(mario)
    print("After GunPowerUp: " + mario.get_abilities())

    mario = StarPowerUp(mario)
    print("After StarPowerUp: " + mario.get_abilities())


if __name__ == "__main__":
    main()
