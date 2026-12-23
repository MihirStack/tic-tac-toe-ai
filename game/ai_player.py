"""Difficulty policies built around the optimal Minimax solver."""

import random

from game.minimax import best_move


class AIPlayer:
    """Choose legal moves with configurable random-move frequency."""

    RANDOM_MOVE_CHANCE = {"EASY": 0.75, "MEDIUM": 0.25, "UNBEATABLE": 0.0}

    def __init__(self, difficulty="UNBEATABLE", rng=None):
        self.difficulty = difficulty.upper()
        if self.difficulty not in self.RANDOM_MOVE_CHANCE:
            raise ValueError("Difficulty must be EASY, MEDIUM, or UNBEATABLE")
        self.rng = rng or random.Random()

    def choose_move(self, board):
        """Return an empty cell index, or None when no move is available."""
        legal_moves = board.legal_moves() if hasattr(board, "legal_moves") else [
            index for index, value in enumerate(board) if value is None
        ]
        if not legal_moves:
            return None
        if self.rng.random() < self.RANDOM_MOVE_CHANCE[self.difficulty]:
            return self.rng.choice(legal_moves)
        return best_move(board)
