import os
import pygame

ASSETS = os.path.join(os.path.dirname(__file__), "Assets")

SCREEN_WIDTH = 640
SCREEN_HEIGHT = 640


def runWinner(winner):
    if winner == 1:
        imagePath = os.path.join(ASSETS, "spr_Player1Won.png")
    else:
        imagePath = os.path.join(ASSETS, "spr_Player2Won.png")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    rawWinner = pygame.image.load(imagePath).convert()
    winnerImage = pygame.transform.scale(rawWinner, (SCREEN_WIDTH, SCREEN_HEIGHT))
    screen.blit(winnerImage, (0, 0))
    pygame.display.flip()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()