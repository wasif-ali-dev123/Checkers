class Board:
    def __init__(self):
        self.board = self.generate_initial_board()
        self.current_player = "black"
        self.winner = None
        self._mid_jump_position = None

    def generate_initial_board(self):
        board = [[None] * 8 for _ in range(8)]
        for row in range(3):
            for col in range(0 if row % 2 == 0 else 1, 8, 2):
                board[row][col] = "b"
        for row in range(5, 8):
            for col in range(0 if row % 2 == 0 else 1, 8, 2):
                board[row][col] = "w"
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

        if not (0 <= start_row < 8 and 0 <= start_col < 8
                and 0 <= end_row < 8 and 0 <= end_col < 8):
            return False

        piece = self.board[start_row][start_col]
        if self.current_player == "black" and piece not in ("b", "bK"):
            return False
        if self.current_player == "white" and piece not in ("w", "wK"):
            return False

        if self.board[end_row][end_col] is not None:
            return False

        # During a multi-jump only the piece that just jumped may move
        if self._mid_jump_position is not None and start != self._mid_jump_position:
            return False

        row_diff = end_row - start_row
        col_diff = end_col - start_col

        # Simple one-square diagonal — only legal when no capture is available
        if abs(row_diff) == 1 and abs(col_diff) == 1:
            if self.can_capture_opponent():
                return False
            if piece == "b" and row_diff < 0:
                return False
            if piece == "w" and row_diff > 0:
                return False
            return True

        # Two-square capture jump
        if abs(row_diff) == 2 and abs(col_diff) == 2:
            if piece == "b" and row_diff < 0:
                return False
            if piece == "w" and row_diff > 0:
                return False
            mid_row = (start_row + end_row) // 2
            mid_col = (start_col + end_col) // 2
            mid_piece = self.board[mid_row][mid_col]
            if self.current_player == "black" and mid_piece in ("w", "wK"):
                return True
            if self.current_player == "white" and mid_piece in ("b", "bK"):
                return True

        return False

    def can_capture_opponent(self):
        own = ("b", "bK") if self.current_player == "black" else ("w", "wK")
        for row in range(8):
            for col in range(8):
                if self.board[row][col] in own and self._can_piece_capture(row, col):
                    return True
        return False

    def _can_piece_capture(self, row, col):
        piece = self.board[row][col]
        if piece is None:
            return False
        targets = ("w", "wK") if self.current_player == "black" else ("b", "bK")
        dirs = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        for dr, dc in dirs:
            if piece == "b" and dr < 0:
                continue
            if piece == "w" and dr > 0:
                continue
            r1, c1 = row + dr, col + dc
            r2, c2 = row + 2 * dr, col + 2 * dc
            if (0 <= r1 < 8 and 0 <= c1 < 8
                    and 0 <= r2 < 8 and 0 <= c2 < 8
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
        if piece == "b" and end_row == 7:
            self.board[end_row][end_col] = "bK"
        elif piece == "w" and end_row == 0:
            self.board[end_row][end_col] = "wK"

    def _handle_winner(self):
        cells = [c for row in self.board for c in row if c is not None]
        if not any(c in ("b", "bK") for c in cells):
            self.winner = "white"
        elif not any(c in ("w", "wK") for c in cells):
            self.winner = "black"
