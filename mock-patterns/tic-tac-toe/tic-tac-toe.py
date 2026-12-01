# Functional Requirements:
# - Each Player in a Game should be able to take turns and place X's or O's on a 3 by 3 Board
# - Each Game requires a maximum of 2 Players to Play
# - The Game should be able to display the current board for each Player
# - Game should validate if player moves are correct
# - The Game should be able to tell which Player won the Game (Getting 3 in a row diagonally or horizontally)
# - Game ends when an end state is reached Won, Lost, Draw
from enum import Enum

class GameStates(Enum):
    IN_PROGRESS = 0
    ENDED = 1

class PlayerStates(Enum):
    WON = 0
    LOST = 1
    DRAW = 2

class Player:
    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol
        self.player_state = None 
    
    def set_player_state(self, state: PlayerStates):
        self.player_state = state

# Board is a 3 by 3 board
# Player can view the board
class Board:
    def __init__(self):
        self.board = [['-' for _ in range(3)] for _ in range(3)]
        
    def reset_board(self):
        # Change game state to in progress
        for r in range(3):
            for c in range(3):
                self.board[r][c] = '-'
        
    def show_board(self):
        for row in self.board:
            print(row)
        
    def check_board(self):
        # Check for if the board has horizontal or vertical and diagonal threes
        # Return True if game has reached end state
        
        # Check Row
        for r in range(3):
            o_cnt, x_cnt = 0, 0
            for c in range(3):
                if self.board[r][c] == 'O':
                    o_cnt += 1
                elif self.board[r][c] == 'X':
                    x_cnt += 1
                if o_cnt == 3 or x_cnt == 3:
                    return (True, 'O' if o_cnt == 3 else 'X')
        
        # Check Column
        for c in range(3):
            o_cnt, x_cnt = 0, 0
            for r in range(3):
                if self.board[r][c] == 'O':
                    o_cnt += 1
                elif self.board.board[r][c] == 'X':
                    x_cnt += 1
                if o_cnt == 3 or x_cnt == 3:
                    return (True, 'O' if o_cnt == 3 else 'X')
                
        # Check Diagonally
        o_cnt, x_cnt = 0, 0
        r, c = 0, 0
        for d in range(3):
            if self.board[r + d][c + d] == 'O':
                o_cnt += 1
            elif self.board[r + d][c + d] == 'X':
                x_cnt += 1
            if o_cnt == 3 or x_cnt == 3:
                return (True, 'O' if o_cnt == 3 else 'X')

        o_cnt, x_cnt = 0, 0
        for d in range(3):
            if self.board[r + d][c - d] == 'O':
                o_cnt += 1
            elif self.board[r + d][c - d] == 'X':
                x_cnt += 1
            if o_cnt == 3 or x_cnt == 3:
                return (True, 'O' if o_cnt == 3 else 'X')
            
        # Check draw condition
        o_cnt, x_cnt = 0, 0
        for r in range(3):
            for c in range(3):
                if self.board[r + d][c - d] == 'O':
                    o_cnt += 1
                elif self.board[r + d][c - d] == 'X':
                    x_cnt += 1
        
        if 9 - (o_cnt + x_cnt) == 0:
            return (True, '-')
                    
        return (False, '')

# Game is a singleton
# Game needs 2 players and a board
# Game has a number of moves even being players[0] and odd being players[1]
class Game(Enum):
    INSTANCE = 'current_game'
    
    def __init__(self, board: Board):
        self.players = []
        self.moves = 0
        self.board = board
        self.game_state: GameStates = GameStates.IN_PROGRESS

    def add_player(self, player: Player):
        self.players.append(player)
        
    def remove_player(self, player: Player):
        self.players.remove(player)
        
    def make_move(self, player, row, col):
        # Make player make a move
        # Afterwards check the board to see if the game is won or not
        # If the game is won indicate that it is won
        if self.game_state == GameStates.IN_PROGRESS:
            if self.players[self.moves % 2] == player:
                if self.moves % 2:
                    self.board[row][col] = 'X'
                else:
                    self.board[row][col] = 'O'
            else:
                print("Cannot make move for this player as they played before")
            self.moves += 1
            has_ended, player_won = self.board.check_board()
            if has_ended:
                self.game_state = GameStates.ENDED
                if player_won == 'X':
                    self.player[1].set_player_state(PlayerStates.WON)
                    self.player[0].set_player_state(PlayerStates.LOST)
                elif player_won == 'O':
                    self.player[1].set_player_state(PlayerStates.LOST)
                    self.player[0].set_player_state(PlayerStates.WON)
                else:
                    self.player[1].set_player_state(PlayerStates.DRAW)
                    self.player[0].set_player_state(PlayerStates.DRAW)
        elif self.game_state == GameStates.ENDED:
            print("Cannot make move because game has ended")
    
    @classmethod
    def get_instance(cls):
        return cls.INSTANCE
    
if __name__ == '__main__':
    pass