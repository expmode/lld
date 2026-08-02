from abc import ABC, abstractmethod
from collections import deque
from enum import Enum, auto


class GameType(Enum):
    STANDARD = auto()


class IObserver(ABC):
    @abstractmethod
    def update(self, msg: str) -> None:
        pass


class ConsoleNotifier(IObserver):
    def update(self, msg: str) -> None:
        print(f"[Notification] {msg}")


class Symbol:
    def __init__(self, mark: str) -> None:
        self.mark = mark

    def get_mark(self) -> str:
        return self.mark


class Board:
    def __init__(self, size: int) -> None:
        self.size = size
        self.empty_cell = Symbol("-")
        self.grid: list[list[Symbol]] = [
            [self.empty_cell for _ in range(size)] for _ in range(size)
        ]

    def is_cell_empty(self, row: int, col: int) -> bool:
        if row < 0 or row >= self.size or col < 0 or col >= self.size:
            return False
        return self.grid[row][col] is self.empty_cell

    def place_mark(self, row: int, col: int, mark: Symbol) -> bool:
        if row < 0 or row >= self.size or col < 0 or col >= self.size:
            return False
        if not self.is_cell_empty(row, col):
            return False
        self.grid[row][col] = mark
        return True

    def get_cell(self, row: int, col: int) -> Symbol:
        if row < 0 or row >= self.size or col < 0 or col >= self.size:
            return self.empty_cell
        return self.grid[row][col]

    def get_size(self) -> int:
        return self.size

    def get_empty_cell(self) -> Symbol:
        return self.empty_cell

    def display(self) -> None:
        print("\n  ", end="")
        for i in range(self.size):
            print(f"{i} ", end="")
        print()

        for i in range(self.size):
            print(f"{i} ", end="")
            for j in range(self.size):
                print(f"{self.grid[i][j].get_mark()} ", end="")
            print()
        print()


class TicTacToePlayer:
    def __init__(self, player_id: int, name: str, symbol: Symbol) -> None:
        self.player_id = player_id
        self.name = name
        self.symbol = symbol
        self.score = 0

    def get_name(self) -> str:
        return self.name

    def get_symbol(self) -> Symbol:
        return self.symbol

    def get_score(self) -> int:
        return self.score

    def increment_score(self) -> None:
        self.score += 1


class TicTacToeRules(ABC):
    @abstractmethod
    def is_valid_move(self, board: Board, row: int, col: int) -> bool:
        pass

    @abstractmethod
    def check_win_condition(self, board: Board, symbol: Symbol) -> bool:
        pass

    @abstractmethod
    def check_draw_condition(self, board: Board) -> bool:
        pass


class StandardTicTacToeRules(TicTacToeRules):
    def is_valid_move(self, board: Board, row: int, col: int) -> bool:
        return board.is_cell_empty(row, col)

    def check_win_condition(self, board: Board, symbol: Symbol) -> bool:
        size = board.get_size()

        for i in range(size):
            win = True
            for j in range(size):
                if board.get_cell(i, j) is not symbol:
                    win = False
                    break
            if win:
                return True

        for j in range(size):
            win = True
            for i in range(size):
                if board.get_cell(i, j) is not symbol:
                    win = False
                    break
            if win:
                return True

        win = True
        for i in range(size):
            if board.get_cell(i, i) is not symbol:
                win = False
                break
        if win:
            return True

        win = True
        for i in range(size):
            if board.get_cell(i, size - 1 - i) is not symbol:
                win = False
                break
        return win

    def check_draw_condition(self, board: Board) -> bool:
        size = board.get_size()
        for i in range(size):
            for j in range(size):
                if board.get_cell(i, j) is board.get_empty_cell():
                    return False
        return True


class TicTacToeGame:
    def __init__(self, board_size: int) -> None:
        self.board = Board(board_size)
        self.players: deque[TicTacToePlayer] = deque()
        self.rules: TicTacToeRules = StandardTicTacToeRules()
        self.observers: list[IObserver] = []
        self.game_over = False

    def add_player(self, player: TicTacToePlayer) -> None:
        self.players.append(player)

    def add_observer(self, observer: IObserver) -> None:
        self.observers.append(observer)

    def notify(self, msg: str) -> None:
        for observer in self.observers:
            observer.update(msg)

    def play(self) -> None:
        if len(self.players) < 2:
            print("Need at least 2 players!")
            return

        self.notify("Tic Tac Toe Game Started!")

        while not self.game_over:
            self.board.display()

            current_player = self.players[0]
            print(
                f"{current_player.get_name()} ({current_player.get_symbol().get_mark()}) - "
                "Enter row and column: ",
                end="",
            )

            row, col = map(int, input().split())

            if self.rules.is_valid_move(self.board, row, col):
                self.board.place_mark(row, col, current_player.get_symbol())
                self.notify(f"{current_player.get_name()} played ({row},{col})")

                if self.rules.check_win_condition(self.board, current_player.get_symbol()):
                    self.board.display()
                    print(f"{current_player.get_name()} wins!")
                    current_player.increment_score()
                    self.notify(f"{current_player.get_name()} wins!")
                    self.game_over = True
                elif self.rules.check_draw_condition(self.board):
                    self.board.display()
                    print("It's a draw!")
                    self.notify("Game is Draw!")
                    self.game_over = True
                else:
                    self.players.rotate(-1)
            else:
                print("Invalid move! Try again.")


class TicTacToeGameFactory:
    @staticmethod
    def create_game(game_type: GameType, board_size: int) -> TicTacToeGame | None:
        if game_type == GameType.STANDARD:
            return TicTacToeGame(board_size)
        return None


if __name__ == "__main__":
    print("=== TIC TAC TOE GAME ===")

    board_size = int(input("Enter board size (e.g., 3 for 3x3): "))

    game = TicTacToeGameFactory.create_game(GameType.STANDARD, board_size)

    notifier = ConsoleNotifier()
    if game is not None:
        game.add_observer(notifier)

        player1 = TicTacToePlayer(1, "Aditya", Symbol("X"))
        player2 = TicTacToePlayer(2, "Harshita", Symbol("O"))

        game.add_player(player1)
        game.add_player(player2)

        game.play()
