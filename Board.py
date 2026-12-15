from enum import Enum
import random
import pygame
from Cell import Cell
from Player import Player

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
        self.colorsForBoard = set()
        self.board = []

        for i in range(self.size):
            row = []
            for j in range(self.size):
                row.append(self.size)
            self.board.append(row)

        for i in range(self.size):
            for j in range(self.size):
                color = random.randint(2, self.numberOfColors)
                self.colorsForBoard.add(color)
                self.board[i][j] = Cell(PlayerEnum.NEUTRAL.value, color)

        self.board[0][0].state = PlayerEnum.P1.value
        self.board[self.size - 1][self.size - 1].state = PlayerEnum.P2.value


    def printBoard(self):

        for i in range(self.size):
            for j in range(self.size):
                print(self.board[i][j].color, end = " ")
            print()


    def legalMoves(self, player: Player):

        hashOfCells = {} #z a sad ne treba
        listOfColors = []
        for i in range(self.size):
            for j in range(self.size):
                if(player.id == self.board[i][j].state):

                    left = j-1
                    right = j+1
                    up = i+1
                    down = i-1

                    if(left >= 0):
                        self.checkCell(i, left, player.id, hashOfCells, listOfColors)
                    if(right < self.size):
                        self.checkCell(i, right, player.id, hashOfCells, listOfColors)
                    if(up < self.size):
                        self.checkCell(up, j, player.id, hashOfCells, listOfColors)
                    if(down >= 0):
                        self.checkCell(down, j, player.id, hashOfCells, listOfColors)

        return listOfColors


    def checkCell(self, i, j, playerId, hashOfCells, listOfColors):

        if(self.board[i][j].getState() != playerId):
            color = self.board[i][j].getColor()
            if(color in hashOfCells):
                hashOfCells[color].append([i,j])
            else:
                listOfColors.append(color)
                hashOfCells[color] = [[i,j]]





    def loadSavedBoard(self, savedBoard):

        for i in range(self.size):
            for j in range(self.size):
                self.board[i][j].setColor( savedBoard[i][j][0])
                self.board[i][j].setState(savedBoard[i][j][1])

        