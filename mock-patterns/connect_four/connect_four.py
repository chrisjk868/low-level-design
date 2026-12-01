"""
Game:
- Tracks the 2 Players, Player turn and the Grid
- Tracks the game state Started, In Progress, Ended
- Tracks who won or if the game ended in a draw

enum GameState:
- In Progress
- Won
- Draw

class Game:
- state: GameState
- player1: Player
- player2: Player
- playerTurn: Player
- winner: Player?
- grid: Grid

+ makeMove(player, column) -> boolean: Allows player to place a disc at a column in the board
+ checkWinOrDraw(player) -> GameState: Checks if a players has either won the game or the game has ended in a draw


Grid:
- Tracks an internal 7 by 6 representation of a grid
- Tracks where each Player has placed a disc
- Placed disks will fall to the lowest possible row in that column
- Checks if a player connected 4 discs in a row diagonally, vertically or horizontally
- Checks if the board is full or not

class Grid:
- grid
- rows
- cols
- player1Placements
- player2Placements

+ placeDisc(player, column) -> int: Let's player place a disc at a column in the Grid
+ validMove(column) -> boolean: Checks if a move that the player makes is valid or not
+ checkWin(player) -> boolean: Checks if a player has connected 4 and won
+ checkFull(column) -> boolean: Checks if a given column is full

Player:
- Tracks which player it is

class Player:
- playerId: int

+ getPlayerId() -> int: returns the player id
"""

from enum import Enum
from typing import Optional

class GameState(Enum):
    IN_PROGRESS = 'IN_PROGRESS'
    WIN = 'WIN'
    DRAW = 'DRAW'

class Player:
    def __init__(self, playerId: int):
        self._player_id = playerId
        
    def getPlayerId(self) -> int:
        return self._player_id

class Grid:
    def __init__(self):
        self._rows = 6
        self._cols = 7
        self._grid = [[None for _ in range(self._cols)] for _ in range(self._rows)]
        
    def validMove(self, col: int) -> bool:
        return col >= 0 and col < self._cols and not self.checkFull(col)
    
    def checkFull(self, col: int) -> bool:
        for row in range(self._cols - 1, -1, -1):
            if not self._grid[row][col]:
                return True
        return False
    
    def placeDisc(self, player: Player, col: int) -> int:
        lowest_row = 0
        for row in range(self._cols - 1, -1, -1):
            if not self._grid[row][col]:
                lowest_row = row
                break
        self._grid[lowest_row][col] = 1 if player.getPlayerId() == 1 else 2
        return lowest_row

    def checkWin(self, player: Player, row: int, col: int) -> bool:
        # check up down left right and the other 4 directions
        cur_r, cur_c = row, col
        pos = [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, 1], [1, 1], [1, -1], [-1, -1]]
        consecutive_discs = [1] * len(pos)    
        for i, (delta_r, delta_c) in enumerate(pos):
            for _ in range(3):
                nxt_r, nxt_c = cur_r + delta_r, cur_c + delta_c
                if nxt_r >= 0 and nxt_r < self._rows and nxt_c >= 0 and nxt_c < self._cols:
                    if self._grid[nxt_r][nxt_c] == player.getPlayerId():
                        pos[i] += 1
                    else:
                        break
                else:
                    break
            if consecutive_discs[i] == 4:
                return True
        return False
    
    def checkDraw(self) -> bool:
        for col in range(self._cols):
            if self.checkFull(col):
                return False
        return True

    
class Game:
    def __init__(self, state: GameState, playerOne: Player, playerTwo: Player):
        self._state = state
        self._playerOne = playerOne
        self._playerTwo = playerTwo
        self._playerTurn = self._playerOne
        self._winner = None
        self._grid = Grid()

    #  Allows player to place a disc at a column in the board
    def makeMove(self, player: Player, col: int) -> bool:
        # Game must be in either IN_PROGRESS or STARTED state
        # Player making the move is on the correct turn
        # Player must place disc in a valid position within the grid
        if self._state != GameState.IN_PROGRESS:
            print(f'Invalid move: Game has already ended')
            return False
            
        if self._playerTurn != player:
            print(f'Invalid move: Wrong player turn')
            return False
            
        if self._grid.validMove(col):
            print(f'Invalid move: Board placement position invalid')
            return False
            
        self._grid.placeDisc(self._playerTurn, col)
        
        # Check if the game is won or draw after each move
        self._state = self.checkWinOrDraw(self._playerTurn)
        
        if self._state == GameState.WIN:
            print(f'Game has ended with player {player.getPlayerId} winning')
            self._winner = player
        elif self._state == GameState.DRAW:
            print(f'Game has ended with a draw')
        
        # Update to next player
        self._playerTurn = (self._playerTwo if self._playerTurn == self._playerOne else self._playerOne)
        return True
    
    # Checks if a players has either won the game or the game has ended in a draw
    def checkWinOrDraw(self, player: Player) -> GameState: 
        if self._grid.checkWin(player): # Check if the game resulted in a win for player
            return GameState.WIN
        elif self._grid.checkDraw():
            return GameState.DRAW
        else:
            return GameState.IN_PROGRESS
