# game/position.py
from __future__ import annotations
from dataclasses import dataclass

COLUMNS = "abcdefgh"
AVAILABLE_INDEX = [0, 1, 2, 3, 4, 5, 6, 7]

@dataclass(frozen=True)
class Position:
    """Represents a tile on the Board.

    Attributes:
        - row: 0\~7 (1\~8)
        - col: 0\~7 (a\~h)
    """

    row: int
    col: int

    def __post_init__(self) -> None:
        """Validate class after construction."""
        if not self.is_valid(self.row, self.col):
            raise ValueError(f"r:{self.row}, c:{self.col} is invalid")

    @classmethod
    def from_notation(cls, notation: str) -> Position:
        """Return the position corresponding to the notation."""
        try:
            if (len(notation) != 2):
                raise ValueError(f"invalid notation ({notation})")
            return (cls(int(notation[1]) - 1, COLUMNS.index(notation[0].lower())))
        except:
            raise ValueError(f"invalid notation ({notation})")

    def to_notation(self) -> str:
        """Return the notation representing the position."""
        return (f"{COLUMNS[self.col]}{self.row + 1}")

    @staticmethod
    def is_valid(row: int, col: int) -> bool:
        """Is the position on the board ?"""
        return (row in AVAILABLE_INDEX and col in AVAILABLE_INDEX)

    def shifted(self, d_row: int, d_col: int) -> Position | None:
        """Return the position with an offset (d_row, d_col) or None if the new Position is not on the board."""
        if not self.is_valid(self.row + d_row, self.col + d_col):
            return None
        return Position(self.row + d_row, self.col + d_col)
