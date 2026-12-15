from Game import Game


def loadGame(saveGameState):

    game = Game(saveGameState["board_size"], saveGameState["number_of_colors"], 
    saveGameState["player_type"], saveGameState["current_player"], saveGameState["board"])

    return game



