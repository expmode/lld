from abc import ABC, abstractmethod
from collections import deque
from enum import Enum, auto
import random


class IObserver(ABC):
    @abstractmethod
    def update(self, msg: str) -> None:
        pass


class SnakeAndLadderConsoleNotifier(IObserver):
    def update(self, msg: str) -> None:
        print(f"[NOTIFICATION] {msg}")


class Dice:
    def __init__(self, faces: int) -> None:
        self.faces = faces

    def roll(self) -> int:
        return random.randint(1, self.faces)


class BoardEntity(ABC):
    def __init__(self, start: int, end: int) -> None:
        self.start_position = start
        self.end_position = end

    def get_start(self) -> int:
        return self.start_position

    def get_end(self) -> int:
        return self.end_position

    @abstractmethod
    def display(self) -> None:
        pass

    @abstractmethod
    def name(self) -> str:
        pass


class Snake(BoardEntity):
    def __init__(self, start: int, end: int) -> None:
        super().__init__(start, end)
        if end >= start:
            print("Invalid snake! End must be less than start.")

    def display(self) -> None:
        print(f"Snake: {self.start_position} -> {self.end_position}")

    def name(self) -> str:
        return "SNAKE"


class Ladder(BoardEntity):
    def __init__(self, start: int, end: int) -> None:
        super().__init__(start, end)
        if end <= start:
            print("Invalid ladder! End must be greater than start.")

    def display(self) -> None:
        print(f"Ladder: {self.start_position} -> {self.end_position}")

    def name(self) -> str:
        return "LADDER"


class Pair:
    def __init__(self, first, second) -> None:
        self.first = first
        self.second = second


class Board:
    def __init__(self, dimension: int) -> None:
        self.size = dimension * dimension
        self.snakes_and_ladders: list[BoardEntity] = []
        self.board_entities: dict[int, BoardEntity] = {}

    def can_add_entity(self, position: int) -> bool:
        return position not in self.board_entities

    def add_board_entity(self, board_entity: BoardEntity) -> None:
        if self.can_add_entity(board_entity.get_start()):
            self.snakes_and_ladders.append(board_entity)
            self.board_entities[board_entity.get_start()] = board_entity

    def setup_board(self, strategy: "BoardSetupStrategy") -> None:
        strategy.setup_board(self)

    def get_entity(self, position: int) -> BoardEntity | None:
        return self.board_entities.get(position)

    def get_board_size(self) -> int:
        return self.size

    def display(self) -> None:
        print("\n=== Board Configuration ===")
        print(f"Board Size: {self.size} cells")

        snake_count = sum(1 for entity in self.snakes_and_ladders if entity.name() == "SNAKE")
        ladder_count = sum(1 for entity in self.snakes_and_ladders if entity.name() == "LADDER")

        print(f"\nSnakes: {snake_count}")
        for entity in self.snakes_and_ladders:
            if entity.name() == "SNAKE":
                entity.display()

        print(f"\nLadders: {ladder_count}")
        for entity in self.snakes_and_ladders:
            if entity.name() == "LADDER":
                entity.display()
        print("=========================")


class BoardSetupStrategy(ABC):
    @abstractmethod
    def setup_board(self, board: Board) -> None:
        pass


class Difficulty(Enum):
    EASY = auto()
    MEDIUM = auto()
    HARD = auto()


class RandomBoardSetupStrategy(BoardSetupStrategy):
    def __init__(self, difficulty: Difficulty) -> None:
        self.difficulty = difficulty

    def _setup_with_probability(self, board: Board, snake_probability: float) -> None:
        board_size = board.get_board_size()
        total_entities = board_size // 10

        for _ in range(total_entities):
            prob = random.random()

            if prob < snake_probability:
                attempts = 0
                while attempts < 50:
                    start = random.randint(10, board_size - 1)
                    end = random.randint(1, start - 1)

                    if board.can_add_entity(start):
                        board.add_board_entity(Snake(start, end))
                        break
                    attempts += 1
            else:
                attempts = 0
                while attempts < 50:
                    start = random.randint(1, board_size - 11)
                    end = random.randint(start + 1, board_size - 1)

                    if board.can_add_entity(start) and end < board_size:
                        board.add_board_entity(Ladder(start, end))
                        break
                    attempts += 1

    def setup_board(self, board: Board) -> None:
        match self.difficulty:
            case Difficulty.EASY:
                self._setup_with_probability(board, 0.3)
            case Difficulty.MEDIUM:
                self._setup_with_probability(board, 0.5)
            case Difficulty.HARD:
                self._setup_with_probability(board, 0.7)
            case _ as unreachable:
                raise AssertionError(f"Unhandled difficulty: {unreachable}")


class CustomCountBoardSetupStrategy(BoardSetupStrategy):
    def __init__(self, num_snakes: int, num_ladders: int, random_positions: bool) -> None:
        self.num_snakes = num_snakes
        self.num_ladders = num_ladders
        self.random_positions = random_positions
        self.snake_positions: list[Pair] = []
        self.ladder_positions: list[Pair] = []

    def add_snake_position(self, start: int, end: int) -> None:
        self.snake_positions.append(Pair(start, end))

    def add_ladder_position(self, start: int, end: int) -> None:
        self.ladder_positions.append(Pair(start, end))

    def setup_board(self, board: Board) -> None:
        if self.random_positions:
            board_size = board.get_board_size()

            snakes_added = 0
            while snakes_added < self.num_snakes:
                start = random.randint(10, board_size - 1)
                end = random.randint(1, start - 1)

                if board.can_add_entity(start):
                    board.add_board_entity(Snake(start, end))
                    snakes_added += 1

            ladders_added = 0
            while ladders_added < self.num_ladders:
                start = random.randint(1, board_size - 11)
                end = random.randint(start + 1, board_size - 1)

                if board.can_add_entity(start) and end < board_size:
                    board.add_board_entity(Ladder(start, end))
                    ladders_added += 1
        else:
            for pos in self.snake_positions:
                if board.can_add_entity(pos.first):
                    board.add_board_entity(Snake(pos.first, pos.second))

            for pos in self.ladder_positions:
                if board.can_add_entity(pos.first):
                    board.add_board_entity(Ladder(pos.first, pos.second))


class StandardBoardSetupStrategy(BoardSetupStrategy):
    def setup_board(self, board: Board) -> None:
        if board.get_board_size() != 100:
            print("Standard setup only works for 10x10 board!")
            return

        board.add_board_entity(Snake(99, 54))
        board.add_board_entity(Snake(95, 75))
        board.add_board_entity(Snake(92, 88))
        board.add_board_entity(Snake(89, 68))
        board.add_board_entity(Snake(74, 53))
        board.add_board_entity(Snake(64, 60))
        board.add_board_entity(Snake(62, 19))
        board.add_board_entity(Snake(49, 11))
        board.add_board_entity(Snake(46, 25))
        board.add_board_entity(Snake(16, 6))

        board.add_board_entity(Ladder(2, 38))
        board.add_board_entity(Ladder(7, 14))
        board.add_board_entity(Ladder(8, 31))
        board.add_board_entity(Ladder(15, 26))
        board.add_board_entity(Ladder(21, 42))
        board.add_board_entity(Ladder(28, 84))
        board.add_board_entity(Ladder(36, 44))
        board.add_board_entity(Ladder(51, 67))
        board.add_board_entity(Ladder(71, 91))
        board.add_board_entity(Ladder(78, 98))
        board.add_board_entity(Ladder(87, 94))


class SnakeAndLadderPlayer:
    def __init__(self, player_id: int, name: str) -> None:
        self.player_id = player_id
        self.name = name
        self.position = 0
        self.score = 0

    def get_name(self) -> str:
        return self.name

    def get_position(self) -> int:
        return self.position

    def set_position(self, pos: int) -> None:
        self.position = pos

    def get_score(self) -> int:
        return self.score

    def increment_score(self) -> None:
        self.score += 1


class SnakeAndLadderRules(ABC):
    @abstractmethod
    def is_valid_move(self, current_pos: int, dice_value: int, board_size: int) -> bool:
        pass

    @abstractmethod
    def calculate_new_position(self, current_pos: int, dice_value: int, board: Board) -> int:
        pass

    @abstractmethod
    def check_win_condition(self, position: int, board_size: int) -> bool:
        pass


class StandardSnakeAndLadderRules(SnakeAndLadderRules):
    def is_valid_move(self, current_pos: int, dice_value: int, board_size: int) -> bool:
        return (current_pos + dice_value) <= board_size

    def calculate_new_position(self, current_pos: int, dice_value: int, board: Board) -> int:
        new_pos = current_pos + dice_value
        entity = board.get_entity(new_pos)

        if entity is not None:
            return entity.get_end()
        return new_pos

    def check_win_condition(self, position: int, board_size: int) -> bool:
        return position == board_size


class SnakeAndLadderGame:
    def __init__(self, board: Board, dice: Dice) -> None:
        self.board = board
        self.dice = dice
        self.players: deque[SnakeAndLadderPlayer] = deque()
        self.rules: SnakeAndLadderRules = StandardSnakeAndLadderRules()
        self.observers: list[IObserver] = []
        self.game_over = False

    def add_player(self, player: SnakeAndLadderPlayer) -> None:
        self.players.append(player)

    def add_observer(self, observer: IObserver) -> None:
        self.observers.append(observer)

    def notify(self, msg: str) -> None:
        for observer in self.observers:
            observer.update(msg)

    def display_player_positions(self) -> None:
        print("\n=== Current Positions ===")
        for player in self.players:
            print(f"{player.get_name()}: {player.get_position()}")
        print("=======================")

    def play(self) -> None:
        if len(self.players) < 2:
            print("Need at least 2 players!")
            return

        self.notify("Game started")
        self.board.display()

        while not self.game_over:
            current_player = self.players[0]

            print(f"\n{current_player.get_name()}'s turn. Press Enter to roll dice...")
            input()

            dice_value = self.dice.roll()
            print(f"Rolled: {dice_value}")

            current_pos = current_player.get_position()

            if self.rules.is_valid_move(current_pos, dice_value, self.board.get_board_size()):
                intermediate_pos = current_pos + dice_value
                new_pos = self.rules.calculate_new_position(current_pos, dice_value, self.board)

                current_player.set_position(new_pos)

                entity = self.board.get_entity(intermediate_pos)
                if entity is not None:
                    is_snake = entity.name() == "SNAKE"
                    if is_snake:
                        print(
                            f"Oh no! Snake at {intermediate_pos}! Going down to {new_pos}"
                        )
                        self.notify(
                            f"{current_player.get_name()} encountered snake at "
                            f"{intermediate_pos} now going down to {new_pos}"
                        )
                    else:
                        print(
                            f"Great! Ladder at {intermediate_pos}! Going up to {new_pos}"
                        )
                        self.notify(
                            f"{current_player.get_name()} encountered ladder at "
                            f"{intermediate_pos} now going up to {new_pos}"
                        )

                self.notify(f"{current_player.get_name()} played. New Position : {new_pos}")
                self.display_player_positions()

                if self.rules.check_win_condition(new_pos, self.board.get_board_size()):
                    print(f"\n{current_player.get_name()} wins!")
                    current_player.increment_score()
                    self.notify(f"Game Ended. Winner is : {current_player.get_name()}")
                    self.game_over = True
                else:
                    self.players.rotate(-1)
            else:
                print(f"Need exact roll to reach {self.board.get_board_size()}!")
                self.players.rotate(-1)


class SnakeAndLadderGameFactory:
    @staticmethod
    def create_standard_game() -> SnakeAndLadderGame:
        board = Board(10)
        strategy = StandardBoardSetupStrategy()
        board.setup_board(strategy)
        dice = Dice(6)
        return SnakeAndLadderGame(board, dice)

    @staticmethod
    def create_random_game(board_size: int, difficulty: Difficulty) -> SnakeAndLadderGame:
        board = Board(board_size)
        strategy = RandomBoardSetupStrategy(difficulty)
        board.setup_board(strategy)
        dice = Dice(6)
        return SnakeAndLadderGame(board, dice)

    @staticmethod
    def create_custom_game(board_size: int, strategy: BoardSetupStrategy) -> SnakeAndLadderGame:
        board = Board(board_size)
        board.setup_board(strategy)
        dice = Dice(6)
        return SnakeAndLadderGame(board, dice)


if __name__ == "__main__":
    print("=== SNAKE AND LADDER GAME ===")

    game: SnakeAndLadderGame | None = None

    print("Choose game setup:")
    print("1. Standard Game (10x10 board with traditional positions)")
    print("2. Random Game with Difficulty")
    print("3. Custom Game")

    choice = int(input())

    if choice == 1:
        game = SnakeAndLadderGameFactory.create_standard_game()
    elif choice == 2:
        board_size = int(input("Enter board size (e.g., 10 for 10x10 board): "))

        print("Choose difficulty:")
        print("1. Easy (more ladders)")
        print("2. Medium (balanced)")
        print("3. Hard (more snakes)")

        diff_choice = int(input())

        match diff_choice:
            case 1:
                diff = Difficulty.EASY
            case 2:
                diff = Difficulty.MEDIUM
            case 3:
                diff = Difficulty.HARD
            case _:
                diff = Difficulty.MEDIUM

        game = SnakeAndLadderGameFactory.create_random_game(board_size, diff)
    elif choice == 3:
        board_size = int(input("Enter board size (e.g., 10 for 10x10 board): "))

        print("Choose custom setup type:")
        print("1. Specify counts only (random placement)")
        print("2. Specify exact positions")

        custom_choice = int(input())

        if custom_choice == 1:
            num_snakes = int(input("Enter number of snakes: "))
            num_ladders = int(input("Enter number of ladders: "))

            strategy = CustomCountBoardSetupStrategy(num_snakes, num_ladders, True)
            game = SnakeAndLadderGameFactory.create_custom_game(board_size, strategy)
        else:
            num_snakes = int(input("Enter number of snakes: "))
            num_ladders = int(input("Enter number of ladders: "))

            strategy = CustomCountBoardSetupStrategy(num_snakes, num_ladders, False)

            for i in range(num_snakes):
                start, end = map(int, input(f"Enter snake {i + 1} start and end positions: ").split())
                strategy.add_snake_position(start, end)

            for i in range(num_ladders):
                start, end = map(
                    int, input(f"Enter ladder {i + 1} start and end positions: ").split()
                )
                strategy.add_ladder_position(start, end)

            game = SnakeAndLadderGameFactory.create_custom_game(board_size, strategy)

    if game is None:
        print("Invalid choice!")
    else:
        notifier = SnakeAndLadderConsoleNotifier()
        game.add_observer(notifier)

        num_players = int(input("Enter number of players: "))

        for i in range(num_players):
            name = input(f"Enter name for player {i + 1}: ")
            player = SnakeAndLadderPlayer(i + 1, name)
            game.add_player(player)

        game.play()
