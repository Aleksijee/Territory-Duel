from enum import Enum
import random
import pygame 
from Cell import Cell

class Board:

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
                self.board[i][j] = Cell(0, random.randint(2, self.numberOfColors))

        self.board[0][0].state = 1
        self.board[self.size - 1][self.size - 1].state = 2

        



    def printBoard(self):

        for i in range(self.size):
            for j in range(self.size):
                print(self.board[i][j].color, end = " ")
            print()


    def legalMoves():


    