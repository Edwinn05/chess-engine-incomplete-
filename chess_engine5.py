import turtle
from pieces import white_pieces,black_pieces,state
from moves import get_moves


class Chess:
    def __init__(self,turn):
        self.label= ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
        self.labeler = turtle.Turtle()
        self.screen = turtle.Screen()
        self.screen.title("CHESS 5")
        self.screen.bgcolor("#000000")
        self.screen.tracer(0)
        self.start_position = -200
        self.size = 40
        self.board = turtle.Turtle()
        self.board.hideturtle()
        self.board.pencolor("#FFFFFF")
        self.board.speed(0)
        self.initial_turn = turn
        self.turn = turn
        self.selected_tile = None
        self.game_over = False
        self.button = turtle.Turtle()
        self.button.hideturtle()
        self.button.speed(0)
    def draw_square(self,t,size,color):
        t.fillcolor(color)
        t.begin_fill()
        for _ in range(4):
            t.forward(size)
            t.left(90)
        t.end_fill()
    
    def create_board(self):
        for row in range(8):
            self.board.penup()
            self.board.goto(self.start_position, row*self.size)
            self.board.pendown()
            for column in range(8):
                x = self.start_position + (column*self.size)
                y = self.start_position + (row*self.size)
                self.board.penup()
                self.board.goto(x,y)
                self.board.pendown()
                
                color = '#4169E1' if (row +column) % 2 == 0 else '#0000FF'
                self.draw_square(self.board, self.size, color)
        
    def place_piece(self,tile,piece):
        col_index = self.label.index(tile[0])
        row_index = int(tile[1]) - 1
        x_centre = self.start_position + (col_index * self.size) + (self.size / 2)
        y_centre = self.start_position + (row_index * self.size) + (self.size / 2)
        symbol = white_pieces.get(piece) or black_pieces.get(piece)
        if not symbol:
            return
        self.labeler.penup()
        self.labeler.goto(x_centre,y_centre - (self.size / 3 ))
        self.labeler.pencolor("white" if "white" in piece else "black")
        self.labeler.write(symbol,align="center",font=("Arial",20,"normal"))

    def clicker(self,x,y):
        if (-60 <= x <= 60) and (-250 <= y <= -210):
            self.reset_game()
            return
        if (self.start_position <= x <= (self.start_position + 8 * self.size)) and (self.start_position <= y <= (self.start_position + 8 * self.size) ):
            column = int((x + 200) // self.size)
            row = int((y + 200) // self.size)
            tile_name = f"{self.label[column]}{row + 1}"

            if self.selected_tile is None:
                if tile_name in state and state[tile_name].startswith(self.turn):
                    self.selected_tile = tile_name
                    print(f"{tile_name} selected")
                    allowed_moves = get_moves(tile_name)
                    if allowed_moves:
                            valid_move = [
                                move for move in allowed_moves
                                if move not in state or not state[move].startswith(self.turn) 
                                ] 
                    self.create_board()
                    if hasattr(self,'valid_destinations'):
                        self.valid_destinations(valid_move)
                        allowed_moves = get_moves(tile_name)
                    self.redraw()
                    self.screen.update() 
                else:print("Empty tile clicked")
            else:
                if tile_name in state and state[tile_name].startswith(self.turn):
                    self.selected_tile = tile_name
                    self.create_board()
                    allowed_moves = get_moves(tile_name)
                    if allowed_moves:
                        valid_move = [
                            m for m in allowed_moves if m not in state or not state[m].startswith(self.turn)
                            ]
                        if hasattr(self, 'valid_destinations'):
                            self.valid_destinations(valid_move)
                        self.valid_destinations(valid_move)
                        self.redraw()
                        self.screen.update()
                        return
                print(f"Moving from {self.selected_tile} to {tile_name}")
                successful_move = self.move_piece(self.selected_tile,tile_name)
                if successful_move:
                    self.selected_tile = None
                    self.create_board()
                    self.redraw()
                    self.check_game_over(self.turn)
                    if self.turn == "white" and not self.game_over:
                        self.screen.ontimer(self.machine_moves,1000)
                else:
                    print("Illegal move! Select a highlighted tile or a different piece.")
                    self.selected_tile = None
                    self.create_board()
                    self.redraw()
            self.screen.update()
        else:
            print("Clicked outside the board")
    def redraw(self):
        self.labeler.clear()
        for position,name in state.items():
            self.place_piece(position,name)

    def move_piece(self, from_tile, to_tile):
        global state
        if from_tile not in state:
            return False
        allowed_moves = get_moves(from_tile)
        if not allowed_moves:
            return False
        current_piece = state[from_tile]
        current_color = "black" if current_piece.startswith("black") else "white"
        valid_moves = [
            move for move in allowed_moves
            if move not in state or not state[move].startswith(current_color)
        ]
        if to_tile in valid_moves:
            state[to_tile] = state.pop(from_tile)
            self.turn = "white" if current_color == "black" else "black"
            return True
        return False
    def machine_moves(self):
        global state
        piece_values = {
            "pawn":10,
            "knight":30,
            "bishop":30,
            "rook":50,
            "queen":90,
            "king":900
        }
        white_tile = [tile for tile,name in state.items() if name.startswith("white")]
        best_score = -1
        best_move = None
        for from_tile in white_tile:
            allowed_moves = get_moves(from_tile)
            if allowed_moves:
                valid_move = [
                    move for move in allowed_moves
                    if state.get(move) is None or state.get(move).startswith("black")
                              ]
                for to_tile in valid_move:
                    current_score = 0
                    target_piece = state.get(to_tile)
                    if target_piece is not None:
                        piece_type = target_piece.replace("black","")
                        current_score = piece_values.get(piece_type,10)
                    else:
                        current_score = 0
                    if current_score > best_score:
                        best_score = current_score
                        best_move = (from_tile,to_tile)
        if best_move:
                from_tile,to_tile = best_move
                state[to_tile] = state.pop(from_tile)
                self.create_board()
                self.redraw()
                self.turn = "black"
                self.check_game_over(self.turn)
                self.screen.update()
                return True
        return False
    def check_game_over(self,player_to_check):
        current_player_tiles = [tile for tile,name in state.items() if name.startswith(player_to_check)]
        total_moves = 0
        for tile in current_player_tiles:
            allowed = get_moves(tile)
            if allowed:
                valid = [m for m in allowed if m not in state or not state[m].startswith(player_to_check)]
                total_moves += len(valid)
            
        king = f"{player_to_check}_king"
        king_exists = any(name == king for name in state.values())
        if total_moves > 0 and king_exists:
            return
        self.game_over = True
        self.labeler.penup()
        self.labeler.goto(0,0)
        self.labeler.pencolor("red")
        if not king_exists:
            winner = "White" if self.turn == "black" else "Black"
            self.labeler.write(f"GAME OVER\n {winner} wins!",align="center",font=('Arial',24,'bold'))
        else:
            winner = "White" if self.turn == "black" else "Black"
            self.labeler.write(f"GAME OVER\n {winner} wins!",align="center",font=('Arial',24,'bold'))
        self.draw_button()
        self.screen.update()                
    def valid_destinations(self,tiles):
        for tile in tiles:
            col_index = self.label.index(tile[0])
            row_index = int(tile[1]) - 1
            
            x = self.start_position + (col_index * self.size)
            y = self.start_position + (row_index *self.size)

            self.board.penup()
            self.board.goto(x,y)
            self.board.pendown()
            self.draw_square(self.board,self.size,"#202020")
    def draw_button(self):
        self.button.clear()
        self.button.penup()
        self.button.goto(-60,-250)
        self.button.pendown()
        self.button.fillcolor("#08FA08")
        self.button.begin_fill()
        for _ in range(2):
            self.button.forward(120)
            self.button.left(90)
            self.button.forward(40)
            self.button.left(90)
        self.button.end_fill()
        self.button.penup()
        self.button.goto(0, -243)
        self.button.pencolor("#000000")
        self.button.write("Play Again", align="center", font=("Arial", 14, "bold"))
        self.screen.update()
    def reset_game(self):
        global state
        print("Reseting game....")
        self.button.clear()
        self.labeler.clear()
        self.game_over = False
        self.selected_tile = None
        self.turn = self.initial_turn
        
        import pieces
        from importlib import reload
        reload(pieces)
        state.clear()
        state.update(pieces.state)
        self.create_board()
        self.redraw()
        self.screen.update()

instance1 = Chess('black')
instance1.create_board()    
for position,name in state.items():  
    instance1.place_piece(position,name)
instance1.screen.onclick(instance1.clicker)
instance1.screen.mainloop()







