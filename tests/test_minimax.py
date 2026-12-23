import pytest

from game.ai_player import AIPlayer
from game.board import WINNING_LINES
from game.minimax import best_move, evaluate, minimax

def test_winning_and_blocking_moves():
    assert best_move(["O","O",None,"X","X",None,None,None,None])==2
    assert best_move(["X","X",None,"O",None,None,None,None,None])==2
def test_terminal_scores_and_legal():
    assert evaluate(["O","O","O",None,None,None,None,None,None])>0
    assert best_move(["X","X","X","O","O",None,None,None,None]) is None
    assert best_move(["X","O","X","X","O","O","O","X","X"]) is None
    assert minimax(["X","O","X","X","O","O","O","X","X"])==0

def test_alpha_beta_matches_unpruned_search():
    def unpruned(cells, maximizing):
        score = evaluate(cells)
        if score != 0 or all(value is not None for value in cells):
            return score
        values = []
        for index, value in enumerate(cells):
            if value is None:
                cells[index] = "O" if maximizing else "X"
                values.append(unpruned(cells, not maximizing))
                cells[index] = None
        return max(values) if maximizing else min(values)

    positions = (
        [None] * 9,
        ["X", None, None, None, "O", None, None, None, None],
        ["X", "O", None, None, "X", None, "O", None, None],
    )
    for position in positions:
        assert minimax(position.copy(), maximizing=True) == unpruned(position.copy(), True)

def test_difficulty_modes_choose_legal_moves_and_validate_names():
    class FixedRandom:
        def __init__(self, value): self.value = value
        def random(self): return self.value
        def choice(self, options): return options[-1]

    board = ["X", None, None, None, "O", None, None, None, None]
    for difficulty in ("EASY", "MEDIUM", "UNBEATABLE"):
        move = AIPlayer(difficulty, rng=FixedRandom(0.5)).choose_move(board)
        assert move in (1, 2, 3, 5, 6, 7, 8)
    assert AIPlayer("EASY", rng=FixedRandom(0.1)).choose_move(board) == 8
    assert AIPlayer("MEDIUM", rng=FixedRandom(0.1)).choose_move(board) == 8
    assert AIPlayer("UNBEATABLE", rng=FixedRandom(0.0)).choose_move(board) == best_move(board)
    with pytest.raises(ValueError):
        AIPlayer("IMPOSSIBLE")
def test_ai_never_loses_all_human_sequences():
    def play(cells,turn):
        if any(all(cells[i]==s for i in line) for line in ((0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)) for s in "XO") or all(cells):
            return not any(all(cells[i]=="X" for i in line) for line in WINNING_LINES)
        if turn=="O":
            m=best_move(cells); cells[m]="O"; result=play(cells,"X"); cells[m]=None; return result
        for m,v in enumerate(cells):
            if v is None:
                cells[m]="X"; result=play(cells,"O"); cells[m]=None
                if not result:return False
        return True
    assert play([None]*9,"X")
