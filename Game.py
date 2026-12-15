from Board import Board
from Board import PlayerEnum
from Player import Player
from DrawBoard import runBoard
import json
import os

class Game():

    def __init__(self, size, numberOfColors, playerType, startingPlayer, savedBoard = None):

        self.playerType = playerType
        self.board = Board(size, numberOfColors)

        if(savedBoard is not None):
            self.board.loadSavedBoard(savedBoard)
        
        self.player1 = Player(size, PlayerEnum.P1.value, (0,0), self.board, savedBoard)
        if(playerType == 'human'):
            self.player2 = Player(size, PlayerEnum.P2.value,(size-1,size-1),self.board, savedBoard)
        elif (playerType == 'robot'):
            self.player2 = Bot(size, colorNekako, PlayerEnum.P2.value, savedBoard)
        else:
            self.player2 = Player(size, PlayerEnum.P2.value, savedBoard) #ovo je slucaj ako se ne posalje string 'player' ili 'bot' pa default je player

            

        if(startingPlayer == 1):
            self.playerList = [self.player1, self.player2]
        else:
            self.playerList = [self.player2, self.player1]



    def startGame(self):

        runBoard(self, self.board, self.playerList)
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



    def SaveGame(self, playerId):

        save = {
            "board_size": self.board.size,
            "player_type": self.playerType,
            "number_of_colors": self.board.numberOfColors,
            "colors_for_board": list(self.board.colorsForBoard),
            "current_player": playerId,
            "board": []
        }

        for row in self.board.board:
            newRow = []
            for cell in row:
                newRow.append([cell.getColor(), cell.getState()])
            save["board"].append(newRow)

        with open("save.json", "w", encoding="utf-8") as file:
            json.dump(save, file, indent=4)
    

    