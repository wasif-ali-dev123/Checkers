# Checkers

A Python implementation of the rules engine for a standard 8×8 checkers game.

## Requirements

- Python 3.11

## Setup

```bash
pip install -r requirements.txt
```

## Running Tests

```bash
pytest
```

---

## Project Structure

```
Checkers/
├── src/
│   ├── pieces.py         # Piece constants and stateless helpers
│   └── board.py          # Board class — all game logic lives here
├── test/
│   └── test_checkers.py  # pytest suite
└── requirements.txt
```

---

## API

### `Board()`

Creates a new game board in the standard starting position. Black moves first.

```python
from src.board import Board

board = Board()
```

---

### `board.get_piece_at(position) -> str | None`

Returns the piece at `position` (a `(row, col)` tuple), or `None` if the cell is empty.

| Return value | Meaning              |
|--------------|----------------------|
| `"b"`        | Black regular piece  |
| `"w"`        | White regular piece  |
| `"bK"`       | Black king           |
| `"wK"`       | White king           |
| `None`       | Empty cell           |

---

### `board.move(from_position, to_position)`

Attempts to move the piece at `from_position` to `to_position` (both `(row, col)` tuples).

- Raises `ValueError('Invalid move')` for any illegal move.
- On a successful **capture**, removes the jumped-over piece from the board.
- On a successful move that reaches the last rank, promotes the piece to a king.
- Switches the active player **unless** a multi-jump is still in progress.

---

### `board.display_board()`

Prints the current board state to stdout. Empty cells are shown as `_`.

---

### `board.current_player`

String — `"black"` or `"white"`. Black always starts.

---

### `board.winner`

`None` until the game is decided. Set to `"black"` or `"white"` when a player has no pieces remaining.

---

## Board Layout

The board is an 8×8 grid indexed as `board[row][col]` where row 0 is the top.

**Initial black piece positions** (rows 0–2):

```
Row 0:  (0,0)  (0,2)  (0,4)  (0,6)
Row 1:  (1,1)  (1,3)  (1,5)  (1,7)
Row 2:  (2,0)  (2,2)  (2,4)  (2,6)
```

**Initial white piece positions** (rows 5–7):

```
Row 5:  (5,1)  (5,3)  (5,5)  (5,7)
Row 6:  (6,0)  (6,2)  (6,4)  (6,6)
Row 7:  (7,1)  (7,3)  (7,5)  (7,7)
```

**Starting board** (`b` = black, `w` = white, `_` = empty):

```
b _ b _ b _ b _   (row 0)
_ b _ b _ b _ b   (row 1)
b _ b _ b _ b _   (row 2)
_ _ _ _ _ _ _ _   (row 3)
_ _ _ _ _ _ _ _   (row 4)
_ w _ w _ w _ w   (row 5)
w _ w _ w _ w _   (row 6)
_ w _ w _ w _ w   (row 7)
```

---

## Rules

### Movement

- Regular pieces move **diagonally forward** one square (black toward higher rows, white toward lower rows).
- A piece may move to either forward diagonal.
- Only the active player's pieces may be moved. Moving out of turn raises `ValueError('Invalid move')`.

### Captures

- If an opponent piece sits diagonally adjacent and the square beyond it is empty, the piece may jump over it, **removing it from the board**.
- **Forced capture:** if any capture is available, the player must take it. Attempting a non-capturing move when a capture exists raises `ValueError('Invalid move')`.

### Kings

- A piece reaching the opponent's back rank is promoted to a king (`bK` / `wK`).
  - Black crowns at **row 7**, white at **row 0**.
- Kings move and capture in all four diagonal directions.
- Kings still move one square at a time (or jump exactly two squares over one piece).

### Multi-Jumps

- Each `move()` call is one jump.
- After a capture, if the same piece can capture again, the turn does **not** switch — the same player must call `move()` again to continue the chain.
- Only the piece that just jumped may continue; you cannot chain jumps across two separate pieces.
- A piece promoted to king mid-chain may (and must) use its new backward-capture ability to continue if available.

### Winning

- A player wins when the opponent has no pieces remaining (`board.winner` is set).
