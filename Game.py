from Board import Board


class Game():

    def __init__(self, size, numberOfColors, playerType, startingPlayer):

        
        if( not (isinstance(startingPlayer) == 'int' and (startingPlayer< 1 or startingPlayer > 2)))
            startingPlayer = 1

        self.board = Board(size, numberOfColors)

        #Trebam da znam dal postoji bot ili imamo dva plejra i treba se zna ko igra prvi

        self.player1 = Player(size)
        if(playerType == 'player'):
            self.player2 = Player(size)
        elsif (playerType == 'bot'):
            self.player2 = Bot()
        else
            self.player2 = Player(size) #ovo je slucaj ako se ne posalje string 'player' ili 'bot' pa default je player
        if(startingPlayer == 1):
            self.playerList = [player1, player2]
        else
            self.playerList = [player2, player1]



    def startGame():
    #napravi se interfejs ili roditeljska klasa za bot-a i player-a samim tim pozivamo insit naziv metode sa istim objektima
        while(true):
            self.playerList[0].play()
            self.playerList.reverse()
                      

            


        
