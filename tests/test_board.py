import pytest
from game.board import Board

def test_board_moves_and_reset():
    b=Board(); assert b.legal_moves()==list(range(9)); b.place(0,"X"); assert b[0]=="X"
    with pytest.raises(ValueError): b.place(0,"O")
    with pytest.raises(ValueError): b.place(9,"X")
    b.reset(); assert b.legal_moves()==list(range(9))

def test_board_rejects_invalid_symbol_and_boolean_index():
    board = Board()
    with pytest.raises(ValueError):
        board.place(0, "Z")
    with pytest.raises(ValueError):
        board.place(True, "X")

def test_board_copy_is_independent():
    board = Board(); board.place(0, "X")
    clone = board.copy(); clone.place(1, "O")
    assert board[1] is None
