class chess_Board:
    def __init__(self):
        self.grid = self.create_board()
    def board(self):
        columns = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
        rows = [1, 2, 3, 4, 5, 6, 7, 8]
        for r in rows:
            for c in columns:
                return f"{c}{r}"
        return self.board
    def create_board(self):
        board = [[' ' for _ in range(8)] for _ in range(8)]    
        board[0][0] = board[0][7] = ' BR' # Black Rook
        board[0][1] = board[0][6] = 'BN' # Black Knight
        board[0][2] = board[0][5]= 'BB' # Black Bishop
        board[0][3] = 'BQ' # Black Queen
        board[0][4] = 'BK' # Black King
        board[7][0] = board[7][7] = 'WR' # White Rook
        board[7][1] = board[7][6] = 'WK' # White Knight
        board[7][2] = board[7][5]= 'WB' # White Bishop
        board[7][3] = 'WQ' # White Queen
        board[7][4] = 'WK' # White King
        for i in range(8):
            board[1][i] = 'BP' # Black Pawn
            board[6][i] = 'WP' # White Pawn 
        return board
chess = chess_Board()
for row in chess.grid:
    print(row)       

