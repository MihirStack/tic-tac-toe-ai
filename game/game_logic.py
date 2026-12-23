"""Game rules and turn management, independent of the user interface."""

from game.board import Board, WINNING_LINES


def winning_line(board, symbol):
    """Return the winning cell indexes for symbol, or None."""
    cells = board.cells if isinstance(board, Board) else board
    return next((line for line in WINNING_LINES if all(cells[index] == symbol for index in line)), None)


def winner(board):
    """Return the winning symbol, if a player has won."""
    return next((symbol for symbol in ("X", "O") if winning_line(board, symbol)), None)


def is_draw(board):
    """Return True when all cells are filled and neither player won."""
    return winner(board) is None and all(value is not None for value in board)


def is_game_over(board):
    """Return True when the board contains a win or a draw."""
    return winner(board) is not None or is_draw(board)


class Game:
    """A match state where X always moves first."""

    def __init__(self):
        self.board = Board()
        self.current_player = "X"

    @property
    def finished(self):
        return is_game_over(self.board)

    def play(self, index, symbol=None):
        """Play the current turn and return the winner, or None."""
        symbol = self.current_player if symbol is None else symbol
        if self.finished:
            raise ValueError("Game is already finished")
        if symbol != self.current_player:
            raise ValueError("It is not this player's turn")
        self.board.place(index, symbol)
        if not self.finished:
            self.current_player = "O" if symbol == "X" else "X"
        return winner(self.board)

    def reset(self):
        """Start a new match with X to move."""
        self.board.reset()
        self.current_player = "X"
