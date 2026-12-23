"""A small mutable 3×3 board with validated moves."""

WINNING_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


class Board:
    """Nine cells indexed from 0 to 8, with empty cells represented by None."""

    SIZE = 3
    CELL_COUNT = SIZE * SIZE

    def __init__(self):
        self.cells = [None] * self.CELL_COUNT

    def reset(self):
        """Clear all cells."""
        self.cells = [None] * self.CELL_COUNT

    def copy(self):
        """Return an independent copy of this board."""
        board = Board()
        board.cells = self.cells.copy()
        return board

    def legal_moves(self):
        """Return the indexes of all unoccupied cells."""
        return [index for index, value in enumerate(self.cells) if value is None]

    def place(self, index, symbol):
        """Place X or O in an empty cell or raise ValueError."""
        if symbol not in ("X", "O"):
            raise ValueError("Symbol must be X or O")
        if not isinstance(index, int) or isinstance(index, bool) or index not in range(self.CELL_COUNT):
            raise ValueError("Cell index must be between 0 and 8")
        if self.cells[index] is not None:
            raise ValueError("Cell is occupied")
        self.cells[index] = symbol

    def __getitem__(self, index):
        return self.cells[index]

    def __iter__(self):
        return iter(self.cells)
