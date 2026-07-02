"""Alpha-beta pruning AI for Connect 4."""

from board import Board
from typing import Tuple


def evaluate(board: Board, player: int) -> int:
    """Heuristic evaluation of the board state.

    Args:
        board: Current board state.
        player: Player number (1 or 2).

    Returns:
        Score estimate favouring the given player.
    """
    raise NotImplementedError("TODO: implement evaluate")


def alpha_beta(board: Board, depth: int, alpha: float, beta: float, maximizing: bool) -> Tuple[int, float]:
    """Find the best move using alpha-beta pruning.

    Args:
        board: Current board state.
        depth: Search depth limit.
        alpha: Alpha bound.
        beta: Beta bound.
        maximizing: True if maximising player's turn.

    Returns:
        (best_column, score).
    """
    raise NotImplementedError("TODO: implement alpha_beta")
