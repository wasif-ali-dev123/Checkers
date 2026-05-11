from src.pieces import (
    BLACK, WHITE, BOARD_SIZE,
    directions, player_pieces, opponent_pieces,
    is_on_board, promotion_row, promote,
)


class Board:
    def __init__(self):
        self.board = self.generate_initial_board()
        self.current_player = "black"
        self.winner = None
        self._mid_jump_position = None

    def generate_initial_board(self):
        board = [[None] * BOARD_SIZE for _ in range(BOARD_SIZE)]
        for row in range(3):
            for col in range(0 if row % 2 == 0 else 1, BOARD_SIZE, 2):
                board[row][col] = BLACK
        for row in range(5, BOARD_SIZE):
            for col in range(0 if row % 2 == 0 else 1, BOARD_SIZE, 2):
                board[row][col] = WHITE
        return board

    def get_piece_at(self, position):
        row, col = position
        return self.board[row][col]

    def display_board(self):
        for row in self.board:
            print(" ".join("_" if cell is None else cell for cell in row))
        print()

    def is_valid_move(self, start, end):
        start_row, start_col = start
        end_row, end_col = end

        if not (is_on_board(start_row, start_col) and is_on_board(end_row, end_col)):
            return False

        piece = self.board[start_row][start_col]
        if piece not in player_pieces(self.current_player):
            return False

        if self.board[end_row][end_col] is not None:
            return False

        if self._mid_jump_position is not None and start != self._mid_jump_position:
            return False

        row_diff = end_row - start_row
        col_diff = end_col - start_col

        if abs(row_diff) not in (1, 2) or abs(col_diff) != abs(row_diff):
            return False

        move_dir = (row_diff // abs(row_diff), col_diff // abs(col_diff))
        if move_dir not in directions(piece):
            return False

        if abs(row_diff) == 1:
            return not self.can_capture_opponent()

        mid_row = (start_row + end_row) // 2
        mid_col = (start_col + end_col) // 2
        return self.board[mid_row][mid_col] in opponent_pieces(self.current_player)

    def can_capture_opponent(self):
        own = player_pieces(self.current_player)
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                if self.board[row][col] in own and self._can_piece_capture(row, col):
                    return True
        return False

    def _can_piece_capture(self, row, col):
        piece = self.board[row][col]
        if piece is None:
            return False
        targets = opponent_pieces(self.current_player)
        for dr, dc in directions(piece):
            r1, c1 = row + dr, col + dc
            r2, c2 = row + 2 * dr, col + 2 * dc
            if (is_on_board(r1, c1) and is_on_board(r2, c2)
                    and self.board[r1][c1] in targets
                    and self.board[r2][c2] is None):
                return True
        return False

    def move(self, from_position, to_position):
        if not self.is_valid_move(from_position, to_position):
            raise ValueError("Invalid move")

        start_row, start_col = from_position
        end_row, end_col = to_position
        is_capture = abs(end_row - start_row) == 2

        self.board[end_row][end_col] = self.board[start_row][start_col]
        self.board[start_row][start_col] = None

        if is_capture:
            mid_row = (start_row + end_row) // 2
            mid_col = (start_col + end_col) // 2
            self.board[mid_row][mid_col] = None

        self._handle_king_promotion(to_position)
        self._handle_winner()

        if is_capture and self._can_piece_capture(end_row, end_col):
            self._mid_jump_position = to_position
        else:
            self._mid_jump_position = None
            self.current_player = "white" if self.current_player == "black" else "black"

    def _handle_king_promotion(self, end):
        end_row, end_col = end
        piece = self.board[end_row][end_col]
        promo = promotion_row(piece)
        if promo is not None and end_row == promo:
            self.board[end_row][end_col] = promote(piece)

    def _handle_winner(self):
        cells = [c for row in self.board for c in row if c is not None]
        if not any(c in player_pieces("black") for c in cells):
            self.winner = "white"
        elif not any(c in player_pieces("white") for c in cells):
            self.winner = "black"
