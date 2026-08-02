class AsteroidFlyweight:
    def __init__(
        self,
        length: int,
        width: int,
        weight: int,
        color: str,
        texture: str,
        material: str,
    ) -> None:
        self.length = length
        self.width = width
        self.weight = weight
        self.color = color
        self.texture = texture
        self.material = material

    def render(
        self, pos_x: int, pos_y: int, velocity_x: int, velocity_y: int
    ) -> None:
        print(
            f"Rendering {self.color}, {self.texture}, {self.material} "
            f"asteroid at ({pos_x},{pos_y}) Size: {self.length}x{self.width} "
            f"Velocity: ({velocity_x}, {velocity_y})"
        )

    @staticmethod
    def get_memory_usage() -> int:
        return 4 * 3 + 40 * 3


class AsteroidFactory:
    flyweights: dict[str, AsteroidFlyweight] = {}

    @classmethod
    def get_asteroid(
        cls,
        length: int,
        width: int,
        weight: int,
        color: str,
        texture: str,
        material: str,
    ) -> AsteroidFlyweight:
        key = f"{length}_{width}_{weight}_{color}_{texture}_{material}"

        if key not in cls.flyweights:
            cls.flyweights[key] = AsteroidFlyweight(
                length, width, weight, color, texture, material
            )

        return cls.flyweights[key]

    @classmethod
    def get_flyweight_count(cls) -> int:
        return len(cls.flyweights)

    @classmethod
    def get_total_flyweight_memory(cls) -> int:
        return cls.get_flyweight_count() * AsteroidFlyweight.get_memory_usage()

    @classmethod
    def cleanup(cls) -> None:
        cls.flyweights.clear()


class AsteroidContext:
    def __init__(
        self,
        flyweight: AsteroidFlyweight,
        pos_x: int,
        pos_y: int,
        vel_x: int,
        vel_y: int,
    ) -> None:
        self.flyweight = flyweight
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.velocity_x = vel_x
        self.velocity_y = vel_y

    def render(self) -> None:
        self.flyweight.render(self.pos_x, self.pos_y, self.velocity_x, self.velocity_y)

    @staticmethod
    def get_memory_usage() -> int:
        return 8 + 4 * 4


class SpaceGameWithFlyweight:
    def __init__(self) -> None:
        self.asteroids: list[AsteroidContext] = []

    def spawn_asteroids(self, count: int) -> None:
        print(f"\n=== Spawning {count} asteroids ===")

        colors = ["Red", "Blue", "Gray"]
        textures = ["Rocky", "Metallic", "Icy"]
        materials = ["Iron", "Stone", "Ice"]
        sizes = [25, 35, 45]

        for i in range(count):
            asteroid_type = i % 3

            flyweight = AsteroidFactory.get_asteroid(
                sizes[asteroid_type],
                sizes[asteroid_type],
                sizes[asteroid_type] * 10,
                colors[asteroid_type],
                textures[asteroid_type],
                materials[asteroid_type],
            )

            self.asteroids.append(
                AsteroidContext(
                    flyweight,
                    100 + i * 50,
                    200 + i * 30,
                    1,
                    2,
                )
            )

        print(f"Created {len(self.asteroids)} asteroid contexts")
        print(f"Total flyweight objects: {AsteroidFactory.get_flyweight_count()}")

    def render_all(self) -> None:
        print("\n--- Rendering first 5 asteroids ---")
        for i in range(min(5, len(self.asteroids))):
            self.asteroids[i].render()

    def calculate_memory_usage(self) -> int:
        context_memory = len(self.asteroids) * AsteroidContext.get_memory_usage()
        flyweight_memory = AsteroidFactory.get_total_flyweight_memory()
        return context_memory + flyweight_memory

    def get_asteroid_count(self) -> int:
        return len(self.asteroids)


if __name__ == "__main__":
    ASTEROID_COUNT = 1_000_000

    print("\nTESTING WITH FLYWEIGHT PATTERN")
    game = SpaceGameWithFlyweight()

    game.spawn_asteroids(ASTEROID_COUNT)
    game.render_all()

    total_memory = game.calculate_memory_usage()

    print("\n=== MEMORY USAGE ===")
    print(f"Total asteroids: {ASTEROID_COUNT}")
    print(f"Memory per asteroid: {AsteroidContext.get_memory_usage()} bytes")
    print(f"Total memory used: {total_memory} bytes")
    print(f"Memory in MB: {total_memory / (1024.0 * 1024.0)} MB")
