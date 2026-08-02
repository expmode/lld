from abc import ABC, abstractmethod


class Cloneable(ABC):
    @abstractmethod
    def clone(self) -> "Cloneable":
        pass


class NPC(Cloneable):
    def __init__(self, name: str, health: int, attack: int, defense: int) -> None:
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        print(f"Setting up template NPC '{name}'")

    @classmethod
    def _from_copy(cls, other: "NPC") -> "NPC":
        instance = cls.__new__(cls)
        instance.name = other.name
        instance.health = other.health
        instance.attack = other.attack
        instance.defense = other.defense
        print(f"Cloning NPC '{instance.name}'")
        return instance

    def clone(self) -> "NPC":
        return NPC._from_copy(self)

    def describe(self) -> None:
        print(
            f"NPC {self.name} [HP={self.health} ATK={self.attack} DEF={self.defense}]"
        )

    def set_name(self, name: str) -> None:
        self.name = name

    def set_health(self, health: int) -> None:
        self.health = health

    def set_attack(self, attack: int) -> None:
        self.attack = attack

    def set_defense(self, defense: int) -> None:
        self.defense = defense


if __name__ == "__main__":
    alien = NPC("Alien", 30, 5, 2)

    alien_copied1 = alien.clone()
    alien_copied1.describe()

    alien_copied2 = alien.clone()
    alien_copied2.set_name("Powerful Alien")
    alien_copied2.set_health(50)
    alien_copied2.describe()
