import pygame  # pyright: ignore[reportMissingImports]
import Board 
from Colors import Colors

pygame.init()
screen = pygame.display.set_mode((640, 640))
running = True


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pass

pygame.quit()

board1 = Board.Board(14, 13) 