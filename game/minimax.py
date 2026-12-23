"""Minimax with alpha-beta pruning; O maximizes and X minimizes."""

from game.board import Board, WINNING_LINES


def _cells(board):
    return board.cells if isinstance(board, Board) else board


def evaluate(board, depth=0):
    """Score a terminal board from O's perspective; draws/live boards score 0."""
    cells = _cells(board)
    for line in WINNING_LINES:
        values = [cells[index] for index in line]
        if values == ["O"] * 3:
            return 10 - depth
        if values == ["X"] * 3:
            return depth - 10
    return 0


def minimax(board, depth=0, alpha=float("-inf"), beta=float("inf"), maximizing=True):
    """Return the best achievable score using depth-aware alpha-beta search."""
    cells = _cells(board)
    score = evaluate(cells, depth)
    if score != 0 or all(value is not None for value in cells):
        return score

    legal_moves = [index for index, value in enumerate(cells) if value is None]
    if maximizing:
        best_score = float("-inf")
        for index in legal_moves:
            cells[index] = "O"
            try:
                best_score = max(best_score, minimax(cells, depth + 1, alpha, beta, False))
            finally:
                cells[index] = None
            alpha = max(alpha, best_score)
            if beta <= alpha:
                break
        return best_score

    best_score = float("inf")
    for index in legal_moves:
        cells[index] = "X"
        try:
            best_score = min(best_score, minimax(cells, depth + 1, alpha, beta, True))
        finally:
            cells[index] = None
        beta = min(beta, best_score)
        if beta <= alpha:
            break
    return best_score


def best_move(board):
    """Return an optimal legal O move, or None if the position is terminal."""
    cells = _cells(board)
    if evaluate(cells) != 0 or all(value is not None for value in cells):
        return None

    best_score = float("-inf")
    chosen_move = None
    for index, value in enumerate(cells):
        if value is not None:
            continue
        cells[index] = "O"
        try:
            score = minimax(cells, depth=1, maximizing=False)
        finally:
            cells[index] = None
        if score > best_score:
            best_score = score
            chosen_move = index
    return chosen_move
