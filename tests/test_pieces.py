# tests/test_pieces.py
import pytest

from game.color import Color
from game.pieces import Bishop, King, Knight, Pawn, Piece, PieceType, Queen, Rook
from game.position import Position

ALL_PIECE_CLASSES = [Pawn, Knight, Bishop, Rook, Queen, King]

# Every (class, color) combination: 6 classes x 2 colors = 12 cases
ALL_COMBINATIONS = [(cls, color) for cls in ALL_PIECE_CLASSES for color in Color]

EXPECTED_TYPES = [
    (Pawn, PieceType.PAWN),
    (Knight, PieceType.KNIGHT),
    (Bishop, PieceType.BISHOP),
    (Rook, PieceType.ROOK),
    (Queen, PieceType.QUEEN),
    (King, PieceType.KING),
]

EXPECTED_SYMBOLS = [
    (Pawn, Color.WHITE, "♙"),
    (Pawn, Color.BLACK, "♟"),
    (Knight, Color.WHITE, "♘"),
    (Knight, Color.BLACK, "♞"),
    (Bishop, Color.WHITE, "♗"),
    (Bishop, Color.BLACK, "♝"),
    (Rook, Color.WHITE, "♖"),
    (Rook, Color.BLACK, "♜"),
    (Queen, Color.WHITE, "♕"),
    (Queen, Color.BLACK, "♛"),
    (King, Color.WHITE, "♔"),
    (King, Color.BLACK, "♚"),
]


# --- Abstract base class --------------------------------------------------------

def test_piece_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Piece(Color.WHITE)


def test_subclass_without_possible_moves_cannot_be_instantiated():
    class Incomplete(Piece):
        piece_type = PieceType.PAWN

        @property
        def symbol(self):
            return "?"

    with pytest.raises(TypeError, match="possible_moves"):
        Incomplete(Color.WHITE)


def test_subclass_without_symbol_cannot_be_instantiated():
    class Incomplete(Piece):
        piece_type = PieceType.PAWN

        def possible_moves(self, position, board):
            return []

    with pytest.raises(TypeError, match="symbol"):
        Incomplete(Color.WHITE)


# --- Concrete pieces -------------------------------------------------------------

@pytest.mark.parametrize("piece_class, color", ALL_COMBINATIONS)
def test_piece_stores_its_color(piece_class, color):
    piece = piece_class(color)
    assert isinstance(piece, Piece)
    assert piece.color == color


@pytest.mark.parametrize("piece_class, expected_type", EXPECTED_TYPES)
def test_piece_type(piece_class, expected_type):
    assert piece_class.piece_type is expected_type
    assert piece_class(Color.WHITE).piece_type is expected_type


@pytest.mark.parametrize("piece_class, color, expected", EXPECTED_SYMBOLS)
def test_symbol(piece_class, color, expected):
    # symbol is a property: no parentheses
    assert piece_class(color).symbol == expected


def test_the_12_symbols_are_all_different():
    symbols = {cls(color).symbol for cls, color in ALL_COMBINATIONS}
    assert len(symbols) == 12


@pytest.mark.parametrize(
    "piece_class, color, expected",
    [
        (Knight, Color.WHITE, "Knight(white)"),
        (Pawn, Color.BLACK, "Pawn(black)"),
        (King, Color.WHITE, "King(white)"),
        (Queen, Color.BLACK, "Queen(black)"),
    ],
)
def test_repr(piece_class, color, expected):
    assert repr(piece_class(color)) == expected


@pytest.mark.parametrize("piece_class", ALL_PIECE_CLASSES)
def test_possible_moves_returns_a_list(piece_class):
    # Board does not exist yet: None is passed instead. This test will
    # evolve in phase 3, when the real move rules are written.
    piece = piece_class(Color.WHITE)
    assert piece.possible_moves(Position(0, 0), None) == []
