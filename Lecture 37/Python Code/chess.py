from abc import ABC, abstractmethod
from enum import Enum, auto
import time


class Color(Enum):
    WHITE = auto()
    BLACK = auto()


class PieceType(Enum):
    KING = auto()
    QUEEN = auto()
    ROOK = auto()
    BISHOP = auto()
    KNIGHT = auto()
    PAWN = auto()


class GameStatus(Enum):
    WAITING = auto()
    IN_PROGRESS = auto()
    COMPLETED = auto()
    ABORTED = auto()


class Position:
    def __init__(self, row: int = 0, col: int = 0) -> None:
        self.row = row
        self.col = col

    def get_row(self) -> int:
        return self.row

    def get_col(self) -> int:
        return self.col

    def is_valid(self) -> bool:
        return 0 <= self.row < 8 and 0 <= self.col < 8

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Position):
            return False
        return self.row == other.row and self.col == other.col

    def __hash__(self) -> int:
        return hash((self.row, self.col))

    def __str__(self) -> str:
        return f"({self.row},{self.col})"

    def to_chess_notation(self) -> str:
        file_char = chr(ord("a") + self.col)
        rank_char = chr(ord("8") - self.row)
        return f"{file_char}{rank_char}"


class Move:
    def __init__(
        self,
        from_pos: Position | None = None,
        to_pos: Position | None = None,
        piece: "Piece | None" = None,
        captured: "Piece | None" = None,
    ) -> None:
        self.from_pos = from_pos
        self.to_pos = to_pos
        self.piece = piece
        self.captured_piece = captured

    def get_from(self) -> Position | None:
        return self.from_pos

    def get_to(self) -> Position | None:
        return self.to_pos

    def get_piece(self) -> "Piece | None":
        return self.piece

    def get_captured_piece(self) -> "Piece | None":
        return self.captured_piece


class Piece(ABC):
    def __init__(self, color: Color, piece_type: PieceType) -> None:
        self.color = color
        self.type = piece_type
        self.has_moved = False

    def get_color(self) -> Color:
        return self.color

    def get_type(self) -> PieceType:
        return self.type

    def get_has_moved(self) -> bool:
        return self.has_moved

    def set_moved(self, moved: bool) -> None:
        self.has_moved = moved

    @abstractmethod
    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        pass

    @abstractmethod
    def get_symbol(self) -> str:
        pass

    def __str__(self) -> str:
        color_str = "W" if self.color == Color.WHITE else "B"
        return color_str + self.get_symbol()


class King(Piece):
    def __init__(self, color: Color) -> None:
        super().__init__(color, PieceType.KING)

    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        moves: list[Position] = []
        directions = [
            (-1, -1), (-1, 0), (-1, 1), (0, -1),
            (0, 1), (1, -1), (1, 0), (1, 1),
        ]

        for d_row, d_col in directions:
            new_pos = Position(current_pos.get_row() + d_row, current_pos.get_col() + d_col)
            if new_pos.is_valid() and not board.is_occupied_by_same_color(new_pos, self.color):
                moves.append(new_pos)
        return moves

    def get_symbol(self) -> str:
        return "K"


class Queen(Piece):
    def __init__(self, color: Color) -> None:
        super().__init__(color, PieceType.QUEEN)

    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        moves: list[Position] = []
        directions = [
            (-1, -1), (-1, 0), (-1, 1), (0, -1),
            (0, 1), (1, -1), (1, 0), (1, 1),
        ]

        for d_row, d_col in directions:
            for i in range(1, 8):
                new_pos = Position(
                    current_pos.get_row() + d_row * i,
                    current_pos.get_col() + d_col * i,
                )
                if not new_pos.is_valid():
                    break
                if board.is_occupied_by_same_color(new_pos, self.color):
                    break
                moves.append(new_pos)
                if board.is_occupied(new_pos):
                    break
        return moves

    def get_symbol(self) -> str:
        return "Q"


class Rook(Piece):
    def __init__(self, color: Color) -> None:
        super().__init__(color, PieceType.ROOK)

    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        moves: list[Position] = []
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for d_row, d_col in directions:
            for i in range(1, 8):
                new_pos = Position(current_pos.get_row() + d_row * i, current_pos.get_col() + d_col * i)
                if not new_pos.is_valid():
                    break
                if board.is_occupied_by_same_color(new_pos, self.color):
                    break
                moves.append(new_pos)
                if board.is_occupied(new_pos):
                    break
        return moves

    def get_symbol(self) -> str:
        return "R"


class Bishop(Piece):
    def __init__(self, color: Color) -> None:
        super().__init__(color, PieceType.BISHOP)

    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        moves: list[Position] = []
        directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]

        for d_row, d_col in directions:
            for i in range(1, 8):
                new_pos = Position(current_pos.get_row() + d_row * i, current_pos.get_col() + d_col * i)
                if not new_pos.is_valid():
                    break
                if board.is_occupied_by_same_color(new_pos, self.color):
                    break
                moves.append(new_pos)
                if board.is_occupied(new_pos):
                    break
        return moves

    def get_symbol(self) -> str:
        return "B"


class Knight(Piece):
    def __init__(self, color: Color) -> None:
        super().__init__(color, PieceType.KNIGHT)

    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        moves: list[Position] = []
        knight_moves = [
            (-2, -1), (-2, 1), (-1, -2), (-1, 2),
            (1, -2), (1, 2), (2, -1), (2, 1),
        ]

        for d_row, d_col in knight_moves:
            new_pos = Position(current_pos.get_row() + d_row, current_pos.get_col() + d_col)
            if new_pos.is_valid() and not board.is_occupied_by_same_color(new_pos, self.color):
                moves.append(new_pos)
        return moves

    def get_symbol(self) -> str:
        return "N"


class Pawn(Piece):
    def __init__(self, color: Color) -> None:
        super().__init__(color, PieceType.PAWN)

    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        moves: list[Position] = []
        direction = -1 if self.color == Color.WHITE else 1

        one_step = Position(current_pos.get_row() + direction, current_pos.get_col())
        if one_step.is_valid() and not board.is_occupied(one_step):
            moves.append(one_step)

            if not self.has_moved:
                two_step = Position(current_pos.get_row() + 2 * direction, current_pos.get_col())
                if two_step.is_valid() and not board.is_occupied(two_step):
                    moves.append(two_step)

        left_capture = Position(current_pos.get_row() + direction, current_pos.get_col() - 1)
        right_capture = Position(current_pos.get_row() + direction, current_pos.get_col() + 1)

        if left_capture.is_valid() and board.is_occupied(left_capture) and not board.is_occupied_by_same_color(left_capture, self.color):
            moves.append(left_capture)

        if right_capture.is_valid() and board.is_occupied(right_capture) and not board.is_occupied_by_same_color(right_capture, self.color):
            moves.append(right_capture)

        return moves

    def get_symbol(self) -> str:
        return "P"


class PieceFactory:
    @staticmethod
    def create_piece(piece_type: PieceType, color: Color) -> Piece | None:
        match piece_type:
            case PieceType.KING:
                return King(color)
            case PieceType.QUEEN:
                return Queen(color)
            case PieceType.ROOK:
                return Rook(color)
            case PieceType.BISHOP:
                return Bishop(color)
            case PieceType.KNIGHT:
                return Knight(color)
            case PieceType.PAWN:
                return Pawn(color)
            case _ as unreachable:
                raise AssertionError(f"Unhandled piece type: {unreachable}")


class Board:
    def __init__(self) -> None:
        self.board: list[list[Piece | None]] = [[None for _ in range(8)] for _ in range(8)]
        self.piece_positions: dict[Position, Piece] = {}
        self.initialize_board()

    def initialize_board(self) -> None:
        self.place_piece(Position(7, 0), PieceFactory.create_piece(PieceType.ROOK, Color.WHITE))
        self.place_piece(Position(7, 1), PieceFactory.create_piece(PieceType.KNIGHT, Color.WHITE))
        self.place_piece(Position(7, 2), PieceFactory.create_piece(PieceType.BISHOP, Color.WHITE))
        self.place_piece(Position(7, 3), PieceFactory.create_piece(PieceType.QUEEN, Color.WHITE))
        self.place_piece(Position(7, 4), PieceFactory.create_piece(PieceType.KING, Color.WHITE))
        self.place_piece(Position(7, 5), PieceFactory.create_piece(PieceType.BISHOP, Color.WHITE))
        self.place_piece(Position(7, 6), PieceFactory.create_piece(PieceType.KNIGHT, Color.WHITE))
        self.place_piece(Position(7, 7), PieceFactory.create_piece(PieceType.ROOK, Color.WHITE))

        for i in range(8):
            self.place_piece(Position(6, i), PieceFactory.create_piece(PieceType.PAWN, Color.WHITE))

        self.place_piece(Position(0, 0), PieceFactory.create_piece(PieceType.ROOK, Color.BLACK))
        self.place_piece(Position(0, 1), PieceFactory.create_piece(PieceType.KNIGHT, Color.BLACK))
        self.place_piece(Position(0, 2), PieceFactory.create_piece(PieceType.BISHOP, Color.BLACK))
        self.place_piece(Position(0, 3), PieceFactory.create_piece(PieceType.QUEEN, Color.BLACK))
        self.place_piece(Position(0, 4), PieceFactory.create_piece(PieceType.KING, Color.BLACK))
        self.place_piece(Position(0, 5), PieceFactory.create_piece(PieceType.BISHOP, Color.BLACK))
        self.place_piece(Position(0, 6), PieceFactory.create_piece(PieceType.KNIGHT, Color.BLACK))
        self.place_piece(Position(0, 7), PieceFactory.create_piece(PieceType.ROOK, Color.BLACK))

        for i in range(8):
            self.place_piece(Position(1, i), PieceFactory.create_piece(PieceType.PAWN, Color.BLACK))

    def place_piece(self, pos: Position, piece: Piece | None) -> None:
        if piece is None:
            return
        self.board[pos.get_row()][pos.get_col()] = piece
        self.piece_positions[pos] = piece

    def remove_piece(self, pos: Position) -> None:
        self.board[pos.get_row()][pos.get_col()] = None
        self.piece_positions.pop(pos, None)

    def get_piece(self, pos: Position) -> Piece | None:
        return self.board[pos.get_row()][pos.get_col()]

    def is_occupied(self, pos: Position) -> bool:
        return self.get_piece(pos) is not None

    def is_occupied_by_same_color(self, pos: Position, color: Color) -> bool:
        piece = self.get_piece(pos)
        return piece is not None and piece.get_color() == color

    def move_piece(self, from_pos: Position, to_pos: Position) -> None:
        piece = self.get_piece(from_pos)
        if piece is not None:
            captured_piece = self.get_piece(to_pos)
            if captured_piece is not None:
                self.piece_positions.pop(to_pos, None)

            self.board[from_pos.get_row()][from_pos.get_col()] = None
            self.board[to_pos.get_row()][to_pos.get_col()] = piece

            self.piece_positions.pop(from_pos, None)
            self.piece_positions[to_pos] = piece

            piece.set_moved(True)

    def find_king(self, color: Color) -> Position:
        for pos, piece in self.piece_positions.items():
            if piece.get_type() == PieceType.KING and piece.get_color() == color:
                return pos
        return Position(-1, -1)

    def get_all_pieces_of_color(self, color: Color) -> list[Position]:
        return [pos for pos, piece in self.piece_positions.items() if piece.get_color() == color]

    def display(self) -> None:
        cell_w = 3

        def print_border() -> None:
            print("  +", end="")
            for _ in range(8):
                print("-" * cell_w + "+", end="")
            print()

        print_border()

        print("  |", end="")
        for file_char in range(ord("a"), ord("i")):
            f = chr(file_char)
            pad = (cell_w - 1) // 2
            print(" " * pad + f + " " * (cell_w - 1 - pad) + "|", end="")
        print()

        print_border()

        for rank in range(8, 0, -1):
            row = 8 - rank
            print(f"{rank} |", end="")

            for file in range(8):
                piece = self.board[row][file]
                piece_str = str(piece) if piece is not None else "  "
                pad = (cell_w - 2) // 2
                print(" " * pad + piece_str + " " * (cell_w - 2 - pad) + "|", end="")

            print(f" {rank}")
            print_border()

        print("  |", end="")
        for file_char in range(ord("a"), ord("i")):
            f = chr(file_char)
            pad = (cell_w - 1) // 2
            print(" " * pad + f + " " * (cell_w - 1 - pad) + "|", end="")
        print()

        print_border()


class ChessRules(ABC):
    @abstractmethod
    def is_valid_move(self, move: Move, board: Board) -> bool:
        pass

    @abstractmethod
    def is_in_check(self, color: Color, board: Board) -> bool:
        pass

    @abstractmethod
    def is_checkmate(self, color: Color, board: Board) -> bool:
        pass

    @abstractmethod
    def is_stalemate(self, color: Color, board: Board) -> bool:
        pass

    @abstractmethod
    def would_move_cause_check(self, move: Move, board: Board, king_color: Color) -> bool:
        pass


class StandardChessRules(ChessRules):
    def is_valid_move(self, move: Move, board: Board) -> bool:
        piece = move.get_piece()
        if piece is None or move.get_from() is None or move.get_to() is None:
            return False

        possible_moves = piece.get_possible_moves(move.get_from(), board)

        valid_destination = any(pos == move.get_to() for pos in possible_moves)
        if not valid_destination:
            return False

        return not self.would_move_cause_check(move, board, piece.get_color())

    def would_move_cause_check(self, move: Move, board: Board, king_color: Color) -> bool:
        if move.get_from() is None or move.get_to() is None:
            return True

        moving_piece = board.get_piece(move.get_from())
        captured_piece = board.get_piece(move.get_to())

        if moving_piece is None:
            return True

        board.remove_piece(move.get_from())
        if captured_piece is not None:
            board.remove_piece(move.get_to())
        board.place_piece(move.get_to(), moving_piece)

        in_check = self.is_in_check(king_color, board)

        board.remove_piece(move.get_to())
        board.place_piece(move.get_from(), moving_piece)
        if captured_piece is not None:
            board.place_piece(move.get_to(), captured_piece)

        return in_check

    def is_in_check(self, color: Color, board: Board) -> bool:
        king_pos = board.find_king(color)
        if king_pos.get_row() == -1:
            return False

        opponent_color = Color.BLACK if color == Color.WHITE else Color.WHITE
        opponent_pieces = board.get_all_pieces_of_color(opponent_color)

        for pos in opponent_pieces:
            piece = board.get_piece(pos)
            if piece is None:
                continue
            moves = piece.get_possible_moves(pos, board)
            for target_pos in moves:
                if target_pos == king_pos:
                    return True
        return False

    def is_checkmate(self, color: Color, board: Board) -> bool:
        if not self.is_in_check(color, board):
            return False

        pieces = board.get_all_pieces_of_color(color)
        for pos in pieces:
            piece = board.get_piece(pos)
            if piece is None:
                continue
            moves = piece.get_possible_moves(pos, board)

            for target_pos in moves:
                move = Move(pos, target_pos, piece, board.get_piece(target_pos))
                if self.is_valid_move(move, board):
                    return False
        return True

    def is_stalemate(self, color: Color, board: Board) -> bool:
        if self.is_in_check(color, board):
            return False

        pieces = board.get_all_pieces_of_color(color)
        for pos in pieces:
            piece = board.get_piece(pos)
            if piece is None:
                continue
            moves = piece.get_possible_moves(pos, board)

            for target_pos in moves:
                move = Move(pos, target_pos, piece, board.get_piece(target_pos))
                if self.is_valid_move(move, board):
                    return False
        return True


class Message:
    def __init__(self, sender_id: str, msg: str) -> None:
        self.sender_id = sender_id
        self.content = msg
        self.timestamp = int(time.time() * 1000)

    def get_sender_id(self) -> str:
        return self.sender_id

    def get_content(self) -> str:
        return self.content

    def get_timestamp(self) -> int:
        return self.timestamp

    def __str__(self) -> str:
        return f"[{self.sender_id}]: {self.content}"


class ChatMediator(ABC):
    @abstractmethod
    def send_message(self, message: Message, user: "User") -> None:
        pass

    @abstractmethod
    def add_user(self, user: "User") -> None:
        pass

    @abstractmethod
    def remove_user(self, user: "User") -> None:
        pass


class Colleague(ABC):
    def __init__(self) -> None:
        self.mediator: ChatMediator | None = None

    @abstractmethod
    def send(self, message: Message) -> None:
        pass

    @abstractmethod
    def receive(self, message: Message) -> None:
        pass

    def set_mediator(self, mediator: ChatMediator) -> None:
        self.mediator = mediator

    def get_mediator(self) -> ChatMediator | None:
        return self.mediator


class User(Colleague):
    def __init__(self, user_id: str, user_name: str) -> None:
        super().__init__()
        self.id = user_id
        self.name = user_name
        self.score = 1000

    def get_id(self) -> str:
        return self.id

    def get_name(self) -> str:
        return self.name

    def get_score(self) -> int:
        return self.score

    def increment_score(self, points: int) -> None:
        self.score += points

    def decrement_score(self, points: int) -> None:
        self.score -= points

    def __str__(self) -> str:
        return f"{self.name} (Score: {self.score})"

    def send(self, message: Message) -> None:
        if self.mediator is not None:
            self.mediator.send_message(message, self)

    def receive(self, message: Message) -> None:
        print(
            f"User {self.name} received message from {message.get_sender_id()}: "
            f"{message.get_content()}"
        )


class Match(ChatMediator):
    def __init__(self, match_id: str, white: User, black: User) -> None:
        self.match_id = match_id
        self.white_player = white
        self.black_player = black
        self.board = Board()
        self.rules: ChessRules = StandardChessRules()
        self.current_turn = Color.WHITE
        self.status = GameStatus.IN_PROGRESS
        self.move_history: list[Move] = []
        self.chat_history: list[Message] = []

        white.set_mediator(self)
        black.set_mediator(self)

        print(
            f"Match started between {white.get_name()} (White) and "
            f"{black.get_name()} (Black)"
        )

    def make_move(self, from_pos: Position, to_pos: Position, player: User) -> bool:
        if self.status != GameStatus.IN_PROGRESS:
            print("Game is not in progress!")
            return False

        player_color = self.get_player_color(player)
        if player_color != self.current_turn:
            print("It's not your turn!")
            return False

        piece = self.board.get_piece(from_pos)
        if piece is None or piece.get_color() != player_color:
            print("Invalid piece selection!")
            return False

        move = Move(from_pos, to_pos, piece, self.board.get_piece(to_pos))

        if not self.rules.is_valid_move(move, self.board):
            print("Invalid move!")
            return False

        self.board.move_piece(from_pos, to_pos)
        self.move_history.append(move)

        print(
            f"{player.get_name()} moved {piece.get_symbol()} from "
            f"{from_pos.to_chess_notation()} to {to_pos.to_chess_notation()}"
        )

        self.board.display()

        opponent_color = Color.BLACK if self.current_turn == Color.WHITE else Color.WHITE
        if self.rules.is_checkmate(opponent_color, self.board):
            self.end_game(player, "checkmate")
            return True
        if self.rules.is_stalemate(opponent_color, self.board):
            self.end_game(player, "stalemate")
            return True

        self.current_turn = opponent_color
        if self.rules.is_in_check(opponent_color, self.board):
            print(f"{self.get_player_by_color(opponent_color).get_name()} is in check!")

        return True

    def quit_game(self, player: User) -> None:
        opponent = self.black_player if player == self.white_player else self.white_player
        self.end_game(opponent, "quit")
        player.decrement_score(50)
        print(f"{player.get_name()} quit the game. Score decreased by 50.")

    def end_game(self, winner: User | None, reason: str) -> None:
        self.status = GameStatus.COMPLETED

        if winner is not None:
            loser = self.black_player if winner == self.white_player else self.white_player
            winner.increment_score(30)
            loser.decrement_score(20)
            print(f"Game ended - {winner.get_name()} wins by {reason}!")
            print(f"Score update: {winner.get_name()} +30, {loser.get_name()} -20")
        else:
            print(f"Game ended in {reason}! No score change.")

    def get_player_color(self, player: User) -> Color:
        return Color.WHITE if player == self.white_player else Color.BLACK

    def get_player_by_color(self, color: Color) -> User:
        return self.white_player if color == Color.WHITE else self.black_player

    def send_message(self, message: Message, user: User) -> None:
        self.chat_history.append(message)

        recipient = self.black_player if user == self.white_player else self.white_player
        recipient.receive(message)
        print(f"Chat in match {self.match_id} - {message.get_content()}")

    def add_user(self, user: User) -> None:
        pass

    def remove_user(self, user: User) -> None:
        self.quit_game(user)

    def get_match_id(self) -> str:
        return self.match_id

    def get_status(self) -> GameStatus:
        return self.status

    def get_white_player(self) -> User:
        return self.white_player

    def get_black_player(self) -> User:
        return self.black_player

    def get_board(self) -> Board:
        return self.board


class MatchingStrategy(ABC):
    @abstractmethod
    def find_match(self, user: User, waiting_users: list[User]) -> User | None:
        pass


class ScoreBasedMatching(MatchingStrategy):
    def __init__(self, tolerance: int) -> None:
        self.score_tolerance = tolerance

    def find_match(self, user: User, waiting_users: list[User]) -> User | None:
        best_match: User | None = None
        best_score_diff = float("inf")

        for waiting_user in waiting_users:
            if waiting_user.get_id() != user.get_id():
                score_diff = abs(waiting_user.get_score() - user.get_score())
                if score_diff <= self.score_tolerance and score_diff < best_score_diff:
                    best_match = waiting_user
                    best_score_diff = score_diff
        return best_match


class GameManager:
    _instance: "GameManager | None" = None

    def __init__(self) -> None:
        self.active_matches: dict[str, Match] = {}
        self.waiting_users: list[User] = []
        self.matching_strategy: MatchingStrategy = ScoreBasedMatching(100)
        self.match_counter = 0

    @classmethod
    def get_instance(cls) -> "GameManager":
        if cls._instance is None:
            cls._instance = GameManager()
        return cls._instance

    def request_match(self, user: User) -> None:
        print(f"{user.get_name()} is looking for a match...")

        opponent = self.matching_strategy.find_match(user, self.waiting_users)

        if opponent is not None:
            self.waiting_users.remove(opponent)

            self.match_counter += 1
            match_id = f"MATCH_{self.match_counter}"
            match = Match(match_id, user, opponent)
            self.active_matches[match_id] = match

            print(f"Match found! {user.get_name()} vs {opponent.get_name()}")
            match.get_board().display()
        else:
            self.waiting_users.append(user)
            print(f"{user.get_name()} added to waiting list.")

    def make_move(self, match_id: str, from_pos: Position, to_pos: Position, player: User) -> None:
        if match_id in self.active_matches:
            match = self.active_matches[match_id]
            match.make_move(from_pos, to_pos, player)

            if match.get_status() == GameStatus.COMPLETED:
                del self.active_matches[match_id]
                print(f"Match {match_id} completed and removed from active matches.")

    def quit_match(self, match_id: str, player: User) -> None:
        if match_id in self.active_matches:
            match = self.active_matches[match_id]
            match.quit_game(player)
            del self.active_matches[match_id]

    def send_chat_message(self, match_id: str, message: str, user: User) -> None:
        if match_id in self.active_matches:
            match = self.active_matches[match_id]
            msg = Message(user.get_id(), message)
            match.send_message(msg, user)

    def get_match(self, match_id: str) -> Match | None:
        return self.active_matches.get(match_id)

    def display_active_matches(self) -> None:
        print("\n=== Active Matches ===")
        for match in self.active_matches.values():
            print(
                f"Match {match.get_match_id()}: "
                f"{match.get_white_player().get_name()} vs "
                f"{match.get_black_player().get_name()}"
            )
        print(f"Total active matches: {len(self.active_matches)}")
        print(f"Users waiting: {len(self.waiting_users)}")


class ChessSystemDemo:
    @staticmethod
    def demonstrate_scholars_mate() -> None:
        print("\n=== Scholar's Mate Demo (4-move checkmate) ===")

        aditya = User("DEMO_1", "Aditya")
        rohit = User("DEMO_2", "Rohit")

        demo_match = Match("DEMO_MATCH", aditya, rohit)
        demo_match.get_board().display()

        print("\nMove 1: White e2-e4")
        demo_match.make_move(Position(6, 4), Position(4, 4), aditya)

        print("\nMove 1: Black e7-e5")
        demo_match.make_move(Position(1, 4), Position(3, 4), rohit)

        print("\nMove 2: White Bf1-c4 (targeting f7)")
        demo_match.make_move(Position(7, 5), Position(4, 2), aditya)

        print("\nMove 2: Black Nb8-c6 (developing)")
        demo_match.make_move(Position(0, 1), Position(2, 2), rohit)

        print("\nMove 3: White Qd1-h5 (attacking f7 and h7)")
        demo_match.make_move(Position(7, 3), Position(3, 7), aditya)

        print("\nMove 3: Black Ng8-f6?? (defending h7 but exposing f7)")
        demo_match.make_move(Position(0, 6), Position(2, 5), rohit)

        print("\nMove 4: White Qh5xf7# (Checkmate!)")
        demo_match.make_move(Position(3, 7), Position(1, 5), aditya)

        if demo_match.get_status() != GameStatus.COMPLETED:
            print("Note: Checkmate detection may need refinement for this position.")

        print("\n=== Testing Chat Functionality ===")
        aditya.send(Message(aditya.get_id(), "Good game!"))
        rohit.send(Message(rohit.get_id(), "Thanks, that was a quick one!"))


if __name__ == "__main__":
    print("=== Chess System with Design Patterns Demo ===")

    ChessSystemDemo.demonstrate_scholars_mate()

    print("\n=== Game Manager Demo ===")
    gm = GameManager.get_instance()

    saurav = User("USER_1", "Saurav")
    manish = User("USER_2", "Manish")
    abhishek = User("USER_3", "Abishek")

    print(f"\nUsers: {saurav}, {manish}, {abhishek}")

    gm.request_match(saurav)
    gm.request_match(manish)
    gm.request_match(abhishek)

    gm.display_active_matches()
