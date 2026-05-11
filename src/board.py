class Board:
    def __init__(self):
        self.board = self.generate_initial_board()
        self.current_player = "black"
        self.winner = None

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

        row_diff = end_row - start_row
        col_diff = end_col - start_col

        if abs(row_diff) != 1 or abs(col_diff) != 1:
            return False

        if piece == "b" and row_diff < 0:
            return False
        if piece == "w" and row_diff > 0:
            return False

        return True

    def move(self, from_position, to_position):
        if not self.is_valid_move(from_position, to_position):
            raise ValueError("Invalid move")

        start_row, start_col = from_position
        end_row, end_col = to_position

        self.board[end_row][end_col] = self.board[start_row][start_col]
        self.board[start_row][start_col] = None
        self.current_player = "white" if self.current_player == "black" else "black"
