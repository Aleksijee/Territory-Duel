#from Action_interface import Action_interface
class Player:
    #Dodao sam pocetni grid i cell
    def __init__(self, size, playerId, cell, grid, savedBoard = None):

        print(playerId)
        self.id = playerId
        self.numberOfOccupiedCells = 1
        self.occupiedCells = []

        if savedBoard is not None:
            for i in range(len(savedBoard)):
                for j in range(len(savedBoard[i])):
                    if savedBoard[i][j][1] == self.id:
                        self.occupiedCells.append((i, j))
        else:
            self.occupiedCells = [cell]
            
        self.grid=grid
        self.size=size
# self.binaryMatrixSize = size
        start_i, start_j = cell
        self.color=self.grid.board[start_i][start_j].getColor()


    #OVde proveravamo sve komsije i rekruzivno idemo kroz grid
    def checkColor(self,i,j,color, op=None):
        left = j-1
        right = j+1
        up = i+1
        down = i-1
        prevState = self.grid.board[i][j].getState()
        self.grid.board[i][j].setState(self.id)
        if (i, j) not in self.occupiedCells:
                self.occupiedCells.append((i, j))
        if op is not None and prevState == op.id and (i,j) in op.occupiedCells:
            op.occupiedCells.remove((i, j))
        if(left >= 0 and color==self.grid.board[i][left].color and self.grid.board[i][left].state!=self.id):
            self.checkColor(i, left, color)
        if(right < self.size and color==self.grid.board[i][right].color and self.grid.board[i][right].state!=self.id):
            self.checkColor(i, right, color)
        if(up < self.size and color==self.grid.board[up][j].color and self.grid.board[up][j].state!=self.id):
            self.checkColor(up,j, color)
        if(down >= 0 and color==self.grid.board[down][j].color and self.grid.board[down][j].state!=self.id):
            self.checkColor(down,j, color)
        #sada ovde trebamo nekako da zavrismo rekurziju tako sto cemo da ih gurnemo u occupied cells i da ih preoboijimo



    def play(self,color, op=None):

        self.color = color

        for i,j in list(self.occupiedCells):
             self.checkColor(i,j, color, op)

        for i, j in self.occupiedCells:
             self.grid.board[i][j].setColor(self.color)
        self.numberOfOccupiedCells = len(self.occupiedCells)



        