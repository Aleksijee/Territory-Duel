import random
from Player import Player


class Bot(Player):

    def __init__(self, size, playerId, cell, grid):
        super().__init__(size, playerId, cell, grid)

    def pay(self):
        pass

    def chooseMove(self, board):
        moves = board.legalMoves(self)
        if not moves:
            return None
        return random.choice(moves)

    def play(self, color, opponent=None):
        super().play(color, opponent)