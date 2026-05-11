"""
Piece constants and pure helper functions.

Everything here is stateless — no board knowledge required.
"""

# Piece literals
BLACK = "b"
WHITE = "w"
BLACK_KING = "bK"
WHITE_KING = "wK"

BOARD_SIZE = 8

# Legal (row_delta, col_delta) pairs for each piece type.
# Kings may move in all four diagonal directions; regular pieces only forward.
_MOVE_DIRECTIONS = {
    BLACK:      [(1,  1), (1, -1)],
    WHITE:      [(-1, 1), (-1, -1)],
    BLACK_KING: [(1,  1), (1, -1), (-1,  1), (-1, -1)],
    WHITE_KING: [(1,  1), (1, -1), (-1,  1), (-1, -1)],
}

_PLAYER_PIECES = {
    "black": (BLACK, BLACK_KING),
    "white": (WHITE, WHITE_KING),
}

_OPPONENT_PIECES = {
    "black": (WHITE, WHITE_KING),
    "white": (BLACK, BLACK_KING),
}

_PROMOTION_ROW = {
    BLACK: BOARD_SIZE - 1,
    WHITE: 0,
}


def directions(piece: str) -> list[tuple[int, int]]:
    """Return the legal move directions for piece."""
    return _MOVE_DIRECTIONS[piece]


def player_pieces(player: str) -> tuple[str, ...]:
    """Return the piece values that belong to player ('black' or 'white')."""
    return _PLAYER_PIECES[player]


def opponent_pieces(player: str) -> tuple[str, ...]:
    """Return the piece values that belong to the opponent of player."""
    return _OPPONENT_PIECES[player]


def is_on_board(row: int, col: int) -> bool:
    """Return True if (row, col) is a valid board coordinate."""
    return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE


def promotion_row(piece: str) -> int | None:
    """
    Return the row at which piece earns king promotion, or None if it is
    already a king (kings cannot be promoted further).
    """
    return _PROMOTION_ROW.get(piece)


def promote(piece: str) -> str:
    """Return the king version of a regular piece."""
    return piece + "K"
