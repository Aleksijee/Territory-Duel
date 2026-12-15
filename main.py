import pygame
import DrawMenu
import DrawBoard
from Game import Game
from loadGame import loadGame

pygame.init()

screen = pygame.display.set_mode((DrawMenu.SCREEN_WIDTH, DrawMenu.SCREEN_HEIGHT))
pygame.display.set_caption("Territory Duel")

DrawMenu.initMenu()

running = True
playClicked = False

while running:
    mousePossition = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if DrawMenu.handleClick(event.pos):
                playClicked = True
                running = False

    DrawMenu.drawMenu(screen, mousePossition)
    pygame.display.flip()

pygame.quit()

if playClicked:
    print("Board size:", DrawMenu.boardSize)
    print("Number of colors:", DrawMenu.numberOfColors)
    print("Player type:", DrawMenu.playerType)
    print("Starting player:", DrawMenu.startingPlayer)
    print("OVO JE SAVED", DrawMenu.savedFile)
    if(DrawMenu.savedFile is not None):
        game = loadGame(DrawMenu.savedFile)
        game.startGame()
    else:
        game = Game(DrawMenu.boardSize, DrawMenu.numberOfColors, DrawMenu.playerType, DrawMenu.startingPlayer)
        game.startGame()
  