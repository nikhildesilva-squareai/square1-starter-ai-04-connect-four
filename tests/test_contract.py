"""Contract tests for Connect 4 AI."""
import pytest
from board import Board
from ai import evaluate, alpha_beta

def test_drop_piece_and_winner():
    b = Board()
    for row in range(4):
        b.drop_piece(0, 1)
    assert b.check_winner() == 1

def test_valid_columns_initial():
    b = Board()
    cols = b.get_valid_columns()
    assert len(cols) == 7

def test_alpha_beta_returns_column():
    b = Board()
    col, score = alpha_beta(b, depth=3, alpha=float("-inf"), beta=float("inf"), maximizing=True)
    assert 0 <= col <= 6
