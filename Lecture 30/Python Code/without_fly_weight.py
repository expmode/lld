class Asteroid:
    def __init__(
        self,
        length: int,
        width: int,
        weight: int,
        color: str,
        texture: str,
        material: str,
        pos_x: int,
        pos_y: int,
        vel_x: int,
        vel_y: int,
    ) -> None:
        self.length = length
        self.width = width
        self.weight = weight
        self.color = color
        self.texture = texture
        self.material = material
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.velocity_x = vel_x
        self.velocity_y = vel_y

    def render(self) -> None:
        print(
            f"Rendering {self.color}, {self.texture}, {self.material} "
            f"asteroid at ({self.pos_x},{self.pos_y}) Size: {self.length}x{self.width} "
            f"Velocity: ({self.velocity_x}, {self.velocity_y})"
        )

    @staticmethod
    def get_memory_usage() -> int:
        return 4 * 7 + 40 * 3


class SpaceGame:
    def __init__(self) -> None:
        self.asteroids: list[Asteroid] = []

    def spawn_asteroids(self, count: int) -> None:
        print(f"\n=== Spawning {count} asteroids ===")

        colors = ["Red", "Blue", "Gray"]
        textures = ["Rocky", "Metallic", "Icy"]
        materials = ["Iron", "Stone", "Ice"]
        sizes = [25, 35, 45]

        for i in range(count):
            asteroid_type = i % 3

            self.asteroids.append(
                Asteroid(
                    sizes[asteroid_type],
                    sizes[asteroid_type],
                    sizes[asteroid_type] * 10,
                    colors[asteroid_type],
                    textures[asteroid_type],
                    materials[asteroid_type],
                    100 + i * 50,
                    200 + i * 30,
                    1,
                    2,
                )
            )

        print(f"Created {len(self.asteroids)} asteroid objects")

    def render_all(self) -> None:
        print("\n--- Rendering first 5 asteroids ---")
        for i in range(min(5, len(self.asteroids))):
            self.asteroids[i].render()

    def calculate_memory_usage(self) -> int:
        return len(self.asteroids) * Asteroid.get_memory_usage()

    def get_asteroid_count(self) -> int:
        return len(self.asteroids)


if __name__ == "__main__":
    ASTEROID_COUNT = 1_000_000

    print("\n TESTING WITHOUT FLYWEIGHT PATTERN")
    game = SpaceGame()

    game.spawn_asteroids(ASTEROID_COUNT)
    game.render_all()

    total_memory = game.calculate_memory_usage()

    print("\n=== MEMORY USAGE ===")
    print(f"Total asteroids: {ASTEROID_COUNT}")
    print(f"Memory per asteroid: {Asteroid.get_memory_usage()} bytes")
    print(f"Total memory used: {total_memory} bytes")
    print(f"Memory in MB: {total_memory / (1024.0 * 1024.0)} MB")
