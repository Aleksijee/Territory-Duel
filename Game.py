from Board import Board
from Board import PlayerEnum

class Game():

    def __init__(self, size, numberOfColors, playerType, startingPlayer):

        
        if( not (isinstance(startingPlayer) == 'int' and (startingPlayer< 1 or startingPlayer > 2)))
            startingPlayer = 1

        self.board = Board(size, numberOfColors)


        self.player1 = Player(size, colorNekako, PlayerEnum.P1)
        if(playerType == 'player'):
            self.player2 = Player(size, colorNekako, PlayerEnum.P2)
        elsif (playerType == 'bot'):
            self.player2 = Bot(size, colorNekako, colorNekako, PlayerEnum.P2)
        else
            self.player2 = Player(size, colorNekako, PlayerEnum.P1) #ovo je slucaj ako se ne posalje string 'player' ili 'bot' pa default je player


        if(startingPlayer == 1):
            self.playerList = [player1, player2]
        else
            self.playerList = [player2, player1]



    def startGame():
    #napravi se interfejs ili roditeljska klasa za bot-a i player-a samim tim pozivamo insit naziv metode sa istim objektima
        while(true):

            self.board.legalMoves(self.playerList[0])
            self.playerList[0].play()
            
            self.playerList.reverse()


            


        
