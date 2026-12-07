# tests/test_position.py
from dataclasses import FrozenInstanceError

import pytest

from game.position import Position

ALL_NOTATIONS = [f"{col}{row}" for col in "abcdefgh" for row in range(1, 9)]

KNIGHT_OFFSETS = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]


# --- Construction ------------------------------------------------------------

def test_corners_have_expected_notation():
    assert Position(0, 0).to_notation() == "a1"
    assert Position(7, 7).to_notation() == "h8"


@pytest.mark.parametrize(
    "row, col",
    [(-1, 0), (0, -1), (8, 0), (0, 8), (-1, -1), (8, 8)],
)
def test_out_of_board_coordinates_raise(row, col):
    with pytest.raises(ValueError) as error:
        Position(row, col)
    # The message must contain the received values, not a wrong notation
    assert f"r:{row}, c:{col}" in str(error.value)


# --- Equality, hash, immutability ---------------------------------------------

def test_equal_positions_are_equal_and_hash_equally():
    a, b = Position(3, 4), Position(3, 4)
    assert a == b
    assert hash(a) == hash(b)
    assert len({a, b}) == 1


def test_different_positions_are_different():
    assert Position(3, 4) != Position(4, 3)


def test_position_is_immutable():
    position = Position(3, 4)
    with pytest.raises(FrozenInstanceError):
        position.row = 5


# --- Notation ------------------------------------------------------------------

@pytest.mark.parametrize(
    "notation, row, col",
    [("a1", 0, 0), ("h8", 7, 7), ("e4", 3, 4), ("a8", 7, 0), ("h1", 0, 7)],
)
def test_from_notation(notation, row, col):
    assert Position.from_notation(notation) == Position(row, col)


def test_from_notation_accepts_uppercase():
    assert Position.from_notation("E4") == Position.from_notation("e4")


@pytest.mark.parametrize("notation", ALL_NOTATIONS)
def test_notation_round_trip(notation):
    assert Position.from_notation(notation).to_notation() == notation


def test_the_64_notations_give_64_distinct_positions():
    assert len({Position.from_notation(n) for n in ALL_NOTATIONS}) == 64


@pytest.mark.parametrize(
    "notation",
    ["", "e", "e44", "e4x", "e4 ", "i1", "a9", "a0", "ee", "44", "4e", "-1"],
)
def test_invalid_notation_raises(notation):
    with pytest.raises(ValueError, match="invalid notation"):
        Position.from_notation(notation)


# --- is_valid ------------------------------------------------------------------

@pytest.mark.parametrize(
    "row, col, expected",
    [
        (0, 0, True),
        (7, 7, True),
        (3, 4, True),
        (8, 0, False),
        (0, 8, False),
        (-1, 0, False),
        (0, -1, False),
    ],
)
def test_is_valid(row, col, expected):
    assert Position.is_valid(row, col) is expected


# --- shifted -------------------------------------------------------------------

@pytest.mark.parametrize(
    "start, d_row, d_col, expected",
    [
        ("a1", 1, 1, "b2"),
        ("a1", 7, 7, "h8"),
        ("h8", -7, -7, "a1"),
        ("e4", 0, 0, "e4"),
        ("e4", -3, 0, "e1"),
        ("e4", -4, 0, None),
        ("a1", -1, 0, None),
        ("a1", 0, -1, None),
        ("a1", 8, 0, None),
        ("h8", 1, 0, None),
        ("h8", 0, 1, None),
    ],
)
def test_shifted(start, d_row, d_col, expected):
    result = Position.from_notation(start).shifted(d_row, d_col)
    if expected is None:
        assert result is None
    else:
        assert result == Position.from_notation(expected)


@pytest.mark.parametrize(
    "start, expected_count",
    [("e4", 8), ("a4", 4), ("a1", 2), ("h8", 2)],
)
def test_knight_destinations_count(start, expected_count):
    position = Position.from_notation(start)
    destinations = [
        p for d in KNIGHT_OFFSETS if (p := position.shifted(*d)) is not None
    ]
    assert len(destinations) == expected_count
