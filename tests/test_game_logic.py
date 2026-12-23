import pytest
from game.board import Board, WINNING_LINES
from game.game_logic import Game, winner, is_draw, is_game_over, winning_line

def test_win_patterns():
    for cells in (["X","X","X",None,None,None,None,None,None],["O",None,None,"O",None,None,"O",None,None],["X",None,None,None,"X",None,None,None,"X"]):
        assert winner(cells) in ("X","O")

@pytest.mark.parametrize("line", WINNING_LINES)
@pytest.mark.parametrize("symbol", ("X", "O"))
def test_every_win_combination(line, symbol):
    cells = [None] * 9
    for index in line:
        cells[index] = symbol
    assert winner(cells) == symbol
    assert winning_line(cells, symbol) == line
def test_draw_and_over():
    b=Board(); b.cells=list("XXOOOXXOX"); assert is_draw(b) and is_game_over(b)
def test_game_turn_and_terminal_protection():
    g=Game(); g.play(0); assert g.current_player=="O"
    for i in [3,1,4,2]: g.play(i)
    assert g.finished
    with pytest.raises(ValueError):
        g.play(5)

def test_game_rejects_wrong_turn_and_reset_restores_x():
    game = Game()
    with pytest.raises(ValueError):
        game.play(0, "O")
    game.play(0)
    game.reset()
    assert game.current_player == "X"
    assert game.board.legal_moves() == list(range(9))
