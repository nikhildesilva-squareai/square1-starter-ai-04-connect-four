"""Connect 4 board and game logic."""

from typing import Optional, List

ROWS = 6
COLS = 7


class Board:
    """Connect 4 game board."""

    def __init__(self):
        """Initialise an empty 6x7 board."""
        raise NotImplementedError("TODO: implement Board.__init__")

    def drop_piece(self, col: int, player: int) -> bool:
        """Drop a piece into a column.

        Args:
            col: Column index (0-6).
            player: 1 or 2.

        Returns:
            True if the piece was placed, False if column is full.
        """
        raise NotImplementedError("TODO: implement drop_piece")

    def check_winner(self) -> Optional[int]:
        """Check for a four-in-a-row winner.

        Returns:
            1, 2, or None.
        """
        raise NotImplementedError("TODO: implement check_winner")

    def get_valid_columns(self) -> List[int]:
        """Return list of columns that are not full."""
        raise NotImplementedError("TODO: implement get_valid_columns")
