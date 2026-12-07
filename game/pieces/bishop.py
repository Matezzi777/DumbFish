from __future__ import annotations
from typing import TYPE_CHECKING

from ..color import Color
from .piece import Piece
from .piece_type import PieceType

if TYPE_CHECKING:
    from ..board import Board
    from ..move import Move
    from ..position import Position

class Bishop(Piece):
    """Represents a bishop."""

    piece_type = PieceType.BISHOP

    @property
    def symbol(self) -> str:
        return "♗" if self.color == Color.WHITE else "♝"

    def possible_moves(self, position:Position, board:Board) -> list[Move]:
        return []