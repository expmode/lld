class NPC:
    def __init__(self, name: str, health: int, attack: int, defense: int) -> None:
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        print(
            f"Creating NPC '{name}' [HP:{health}, ATK:{attack}, DEF:{defense}]"
        )

    def describe(self) -> None:
        print(
            f"  NPC: {self.name} | HP={self.health} ATK={self.attack} DEF={self.defense}"
        )


if __name__ == "__main__":
    alien = NPC("Alien", 30, 5, 2)
    alien.describe()

    alien2 = NPC("Powerful Alien", 30, 5, 5)
    alien2.describe()
