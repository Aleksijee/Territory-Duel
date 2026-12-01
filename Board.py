from enum import Enum
import random
import pygame 

class CellState(Enum):
    NEUTRAL = 0
    P1 = 1
    P2 = 2

class Cell:
    def __init__(self, state, color):
        self.state = state
        self.color = color


class Board:
    def __init__(self, size, numberOfColors):
        if not 2 <= size <= 30:
            raise ValueError("Invalid board size.")

        if not 2 <= numberOfColors <= 15:
            raise ValueError("Invalid number of colors.")
        self.size =  size
        self.numberOfColors = numberOfColors

        
def generateBoard(size, numberOfColors):
    N = size
    K = numberOfColors
    for i in N:
        for j in N:
            print(random.randint(2,15))
        
