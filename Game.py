from Board import Board
from Board import PlayerEnum
from Player import Player
from DrawBoard import runBoard

class Game():

    def __init__(self, size, numberOfColors, playerType, startingPlayer):

        self.board = Board(size, numberOfColors)

        self.player1 = Player(size, PlayerEnum.P1.value)
        if(playerType == 'human'):
            self.player2 = Player(size, PlayerEnum.P2.value)
        elif (playerType == 'robot'):
            self.player2 = Bot(size, colorNekako, PlayerEnum.P2.value)
        else:
            self.player2 = Player(size, PlayerEnum.P2.value) #ovo je slucaj ako se ne posalje string 'player' ili 'bot' pa default je player


        if(startingPlayer == 1):
            self.playerList = [self.player1, self.player2]
        else:
            self.playerList = [self.player2, self.player1]



    def startGame(self):
        
        runBoard(self.board, self.playerList)
        # while(true):
            
        #     allowedColorChoices, hashOfCells = self.board.legalMoves(self.playerList[0])

        #     #play mora uradis ovo nisi
        #     self.playerList[0].play()
        #     self.playerList.reverse()
            
        #     #player naredni nema vazeci potez vise zato je izgubio
        #     if(len(listOfColors) == 0):
        #         print(f"Player {self.playerList[1].id} has won!")
        #         break

        #     #player naredni nema vise zauzetih polja jer ga drugi player pojeo
        #     if(self.playerList[0].numberOfOccupiedCells == 0):
        #         print(f"Player {self.playerList[1].id} has won!")
        #         break
            



            


        
