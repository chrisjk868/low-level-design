"""
Functional Requirements:
- A Game should allow 2 Players to play the game at once
- A Game will contain a Board (8 x 8), 2 different Players (B, W), and 16 different Chess Pieces for each Player
- We should be able to view the Board of the game
- Players can make moves on the Chess Board, and we should be able to tell if the move is valid or not
- We should be able to check for when an end state is reached (Checkmate, Stalemate), if not then the Game continues

Entities:
Piece: Abstract Base Class for all possible pieces in the Game
- get_side(): B or W
- get_type(): King Queen Rook Bishop Pawn Knight
- can_move(src, dest): Checks if current piece can move to new dest from src 

King:
- can_move(src, dest, board): 1 unit Diagonally or Horizontally or Vertically

Queen:
- can_move(src, dest, board): Diagonally or Horizontally or Vertically

Knight:
- can_move(src, dest, board): 2 up 1 right, 2 up 1 left,
                       2 right 1 up, 2 right 1 down,
                       2 down 1 right, 2 down 1 left,
                       2 left 1 up, 2 left 1 down   

Rook:
- can_move(src, dest, board): Horizontally or Vertically

Bishop:
- can_move(src, dest, board): Diagonally 

Pawn:
- can_move(src, dest, board): Forwards and Diagonally Forwards 

Board: 
- attributes: 8 by 8 grid, 32 Pieces
- view_board(): returns the view of the board

Game: Singleton
- attributes: (2 Players, turns)
- make_move(player, piece, dest): moves piece from current position to dest
- add_player(player): Adds player to game
- is_stalemate(): checks if game is in stalemate -> returns True else False
- is_checkmate(): checks if game is in checkmate -> returns Winner else None

Player:
- attributes: name, side, pieces, taken
- get_pieces(): returns all available pieces of the player
- get_taken(): returns pieces that player took

"""

from enum import Enum
from abc import ABC, abstractmethod


class ChessFactory(ABC):
    @abstractmethod
    def get_piece(self):
        pass
    

class ChessPiece(ABC):
    def __init__(self, row, col, side):
        self.row = row
        self.col = col
        self.side = side
        super().__init__()
        
    def can_move(self, src, dest, board):
        dest_r, dest_c = dest
        if 0 < dest_r or dest_r >= 8 or 0 < dest_c or dest_c >= 8 or board[dest_r][dest_c].get_side() == self.side:
            return False
    
    def get_side(self):
        return self.side
    
    @abstractmethod
    def get_type(self):
        pass
    

class King(ChessPiece):
    
    def __init__(self, row, col, side):
        super().__init__(row, col, side)
    
    def can_move(self, src, dest, board):
        super().can_move(src, dest, board)
        d_r, d_c = dest[0] - src[0], dest[1] - src[1]
        return super().can_move(src, dest, board) and (d_r, d_c) in [(1, 0), (-1, 0), (0, -1), (0, 1)]
    
class Queen(ChessPiece):
    
    def __init__(self, row, col, side):
        super().__init__(row, col, side)
    
    def can_move(self, src, dest, board):
        super().can_move(src, dest, board)
        d_r, d_c = abs(dest[0] - src[0]), abs(dest[1] - src[1])
        h_diffs, v_diffs = set([(0, i) for i in range(1, 8)]), set([(i, 0) for i in range(1, 8)])
        d_diffs = set([(i, i) for i in range(1, 8)])
        return super().can_move(src, dest, board) and (d_r, d_c) in h_diffs or (d_r, d_c) in v_diffs or (d_r, d_c) in d_diffs

class Knight(ChessPiece):
    def can_move(self, src, dest, board):
        super().can_move(src, dest, board)

class Bishop(ChessPiece):
    
    def __init__(self, row, col, side):
        super().__init__(row, col, side)
    
    def can_move(self, src, dest, board):
        d_r, d_c = abs(dest[0] - src[0]), abs(dest[1] - src[1])
        d_diffs = set([(i, i) for i in range(1, 8)])
        return super().can_move(src, dest, board) and (d_r, d_c) in d_diffs

class Rook(ChessPiece):
    
    def __init__(self, row, col, side):
        super().__init__(row, col, side)
    
    def can_move(self, src, dest, board):
        super().can_move(src, dest, board)
        d_r, d_c = abs(dest[0] - src[0]), abs(dest[1] - src[1])
        h_diffs, v_diffs = set([(0, i) for i in range(1, 8)]), set([(i, 0) for i in range(1, 8)])
        return super().can_move(src, dest, board) and (d_r, d_c) in h_diffs or (d_r, d_c) in v_diffs
    
class Pawn(ChessPiece):
    
    def __init__(self, row, col, side):
        super().__init__(row, col, side)
    
    def can_move(self, src, dest, board):
        super().can_move(src, dest, board)


class Board:
    def __init__(self):
        self.board = [[None for _ in range(8)] for _ in range(8)]
        # Append all chess pieces here to correct positions
        self.board[0][0] = Rook(0, 0, 'W')
        self.board[0][1] = Knight(0, 1, 'W')
        self.board[0][2] = Bishop(0, 2, 'W')
        self.board[0][3] = King(0, 3, 'W')
        self.board[0][4] = Queen(0, 4, 'W')
        self.board[0][5] = Bishop(0, 5, 'W')
        self.board[0][6] = Knight(0, 6, 'W')
        self.board[0][7] = Rook(0, 7, 'W')
        for i in range(8):
            self.board[1][i] = Pawn(1, i, 'W')
            
        for i in range(8):
            self.board[6][i] = Pawn(6, i, 'B')
        self.board[7][0] = Rook(7, 0, 'B')
        self.board[7][1] = Knight(7, 1, 'B')
        self.board[7][2] = Bishop(7, 2, 'B')
        self.board[7][3] = King(7, 3, 'B')
        self.board[7][4] = Queen(7, 4, 'B')
        self.board[7][5] = Bishop(7, 5, 'B')
        self.board[7][6] = Knight(7, 6, 'B')
        self.board[7][7] = Rook(7, 7, 'B')
        
    def move_piece(self, src, dest):
        src_r, src_c = src
        dest_r, dest_c = dest
        self.board[src_r][src_c], self.board[dest_r][dest_c] = None, self.board[src_r][src_c]
        
    def get_piece(self, r, c):
        return self.board[r][c]
    
    def view_board(self):
        for r in self.board:
            print(r)

class Player:
    def __init__(self, name, side):
        self.name = name
        self.side = side
        self.taken = set()
        if side == 'W':
            self.pieces = {'Queen': [(0, 4)], 'Knight': [(0, 1), (0, 6)], 'Bishop': [(0, 2), (0, 5)], 'Rook': [(0, 0), (0, 7)], 'King': [(0, 3)], 'Pawn': [(1, i) for i in range(8)]}
        else:
            self.pieces = {'Queen': [(7, 4)], 'Knight': [(7, 1), (7, 6)], 'Bishop': [(7, 2), (7, 5)], 'Rook': [(7, 0), (7, 7)], 'King': [(7, 3)], 'Pawn': [(6, i) for i in range(8)]}
    
    def get_pieces(self):
        return set([ coords for p, coords in self.pieces.items() if len(coords) > 0])

class Game(Enum):
    
    GAME = 'games'
    
    def __init__(self, _):
        self.board = Board()
        self.players = []
        self.turns = 0
        pass
    
    def start(self):
        while True:
            winner = self.__is_checkmate()
            if winner != None:
                return f'{winner} won'
            if self.__is_stalemate():
                return f'Game is drawn'
            p = self.turns % 2
            available_pieces = self.players[p].get_pieces()
            src_coords = int(input("Enter start row and column e.g. (r,c):"))
            dest_coords = int(input("Enter end row and column e.g. (r,c):"))
            src_r, src_c = src_coords.split(',')
            dest_r, dest_c = src_coords.split(',')
            if (src_r, src_c) in available_pieces and self.board.get_piece(src_r, src_c).can_move(dest_coords):
                self.board.move_piece()
                self.board.view_board()
            else:
                print(f'Invalid move please try again ...')
            self.turns += 1
            
    def add_player(self, player):
        if len(self.players) < 2:
            self.players.append(player)
        else:
            print('Maximum players reached')
    
    def __is_checkmate(self):
        pass
    
    def __is_stalemate(self):
        pass    
    
    @classmethod
    def get_instance(cls):
        return cls.GAME
