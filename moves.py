from pieces import state
def pawn_moves(position):
        piece = state[position]
        column= position[0].upper()
        row = int(position[1])
        if piece.startswith("white"):
             direction = 1
             starting_row = (row == 2)
        else:
             direction= -1
             starting_row = (row == 7)
        pawn_moves = []
        next_row = row + direction
        if 1 <= next_row <= 8:
            pawn_moves.append(f"{column}{next_row}")
        if starting_row:
            double_row = row + (2 * direction)
            if 1 <= double_row <= 8:
                 pawn_moves.append(f"{column}{double_row}")
        return pawn_moves

def rook_moves(position):
        board_positions = [f'{col}{row}' for col in "ABCDEFGH" for row in range(1,9)]
        #rook_directions = [(1,0),(-1,0),(0,1),(0,-1)]
        column = position[0].upper() 
        row = int(position[1])
        possible_moves = []
        for i in board_positions:
            col = i[0]
            r = int(i[1])
            if col == column or r == row:
                possible_moves.append(i)
                possible_moves.remove(i) if i == position else None
        return possible_moves
def knight_moves(position):
        knight_directions = [
            (2, 1), (2, -1), (-2, 1), (-2, -1),
            (1, 2), (1, -2), (-1, 2), (-1, -2)]
        column = ord(position[0]) - ord('A') + 1 
        row = int(position[1])  
        possible_moves = []
        for direction in knight_directions:
            new_column = column + direction[0]
            new_row = row + direction[1]
            if 1 <= new_column <= 8 and 1 <= new_row <= 8:
                new_position = chr(new_column + ord('A') - 1) + str(new_row)
                possible_moves.append(new_position)
        return possible_moves
def bishop_moves(position):
        board_positions = [f'{col}{row}' for col in "ABCDEFGH" for row in range(1,9)]
       #bishop_directions = [(1,1),(1,-1),(-1,1),(-1,-1)]
        column = position[0].upper() 
        row = int(position[1])
        possible_moves = []
        for i in board_positions:
            col = i[0]
            r = int(i[1])
            if abs(ord(col) - ord(column)) == abs(r - row):
                possible_moves.append(i)
                possible_moves.remove(i) if i == position else None
        return possible_moves
def queen_moves(position):
        board_positions = [f'{col}{row}' for col in "ABCDEFGH" for row in range(1,9)]
        #queen_directions = [(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]
        column = position[0].upper() 
        row = int(position[1])
        possible_moves = []
        for i in board_positions:
            col = i[0]
            r = int(i[1])
            if col == column or r == row or abs(ord(col) - ord(column)) == abs(r - row):
                possible_moves.append(i)
                possible_moves.remove(i) if i == position else None
        return possible_moves
def king_moves(position):
        king_directions = [
            (0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1)]
        column = ord(position[0].upper()) - ord('A') + 1
        row = int(position[1])
        possible_moves = []
        for direction in king_directions:
            new_column = column + direction[0]
            new_row = row + direction[1]
            if 1 <= new_column <= 8 and 1 <= new_row <= 8:
                new_position = chr(new_column + ord('A') - 1) + str(new_row)
                possible_moves.append(new_position)
        return possible_moves  
def get_moves(tile):
    piece_type = state[tile]
    if 'pawn' in piece_type: return pawn_moves(tile)
    elif 'rook' in piece_type: return rook_moves(tile)
    elif 'knight' in piece_type: return knight_moves(tile)
    elif 'bishop' in piece_type: return bishop_moves(tile)
    elif 'queen' in piece_type: return queen_moves(tile)
    elif 'king' in piece_type: return king_moves(tile)
    return []
