from Action_interface import Action_interface

class Player(Action_interface):

    def __init__(self, size, color):
        self.selectedColor = color
        self.occupiedCells = []

        for i in range(size):
            row = []
            for j in range(size):
                row.append(size)

            self.occupiedCells.append(row)

            
        for i in range(size):
            for j in range(size):
                self.occupiedCells[i][j] = 0

        

    def setOccupiedCells(listOfCoordinates):

        for i in range(len(listOfCoordinates)):
            self.occupiedCells[listOfCoordinates[i].i, listOfCoordinates[i].j] = 1


    def play():
        pass




        