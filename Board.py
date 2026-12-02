from enum import Enum
import random
import pygame 
from Cell import Cell

class PlayerEnum(Enum):
    NEUTRAL = 0
    P1 = 1
    P2 = 2

class Board():

    def __init__(self, size, numberOfColors):
        if not 2 <= size <= 30:
            raise ValueError("Invalid board size")

        if not 2 <= numberOfColors <= 15:
            raise ValueError("Invalid number of colors")

        self.size =  size
        self.numberOfColors = numberOfColors

        self.board = []
        for i in range(self.size):
            row = []
            for j in range(self.size):
                row.append(self.size)
            self.board.append(row)

        for i in range(self.size):
            for j in range(self.size):
                self.board[i][j] = Cell(PlayerEnum.NEUTRAL, random.randint(2, self.numberOfColors))

        self.board[0][0].state = PlayerEnum.P1
        self.board[self.size - 1][self.size - 1].state = PlayerEnum.P2
        

        



    def printBoard(self):

        for i in range(self.size):
            for j in range(self.size):
                print(self.board[i][j].color, end = " ")
            print()


    # def legalMoves():
    #     #koristis binarnu matricu i proveris kada nadjes na 1 levo desno gore dole


    