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
