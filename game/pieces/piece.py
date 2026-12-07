# game/pieces/piece.py
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from ..color import Color
from .piece_type import PieceType

if TYPE_CHECKING:
    from ..board import Board
    from ..move import Move
    from ..position import Position


class Piece(ABC):
    """Base class of all chess pieces.

    A piece knows its color and its type, but NOT its position:
    the Board is the only owner of positions.
    """

    piece_type: PieceType

    def __init__(self, color: Color) -> None:
        """Create a piece of the given color."""
        self.color = color

    @property
    @abstractmethod
    def symbol(self) -> str:
        """Return the symbol of the Piece."""

    @abstractmethod
    def possible_moves(self, position: Position, board: Board) -> list[Move]:
        """Return the pseudo-legal moves of this piece from `position`.

        "Pseudo-legal" means moves that follow the piece's movement rules,
        without checking whether they leave the player's own king in check
        (that filtering is done later, at the Game level).
        """

    def __repr__(self) -> str:
        """Readable representation for debugging, e.g. Knight(white)."""
        return f"{self.piece_type.value}({self.color.value})"