import pygame  # pyright: ignore[reportMissingImports]
from Board import Board
from Colors import Colors, COLOR_MAP
from Player import Player
from Board import PlayerEnum
from Bot import Bot
from DrawWinner import runWinner
import os


def drawGrid(board, canvasSize, startPosition):
    cellSize=canvasSize/board.size

    for i in range(board.size):
        for j in range(board.size):
            x = startPosition[0] + j * cellSize
            y = startPosition[1] + i * cellSize

            cell = board.board[i][j]
            cellState = cell.state
            color = COLOR_MAP[Colors(cell.color)]
            drawCell(screen, cellSize, (x, y), color, cellState)


def drawCell(screen, cellSize, position, color, state):
    pygame.draw.rect(screen, color,
                    (position[0], position[1], cellSize, cellSize)
                    )
    centerX = int(position[0] + cellSize / 2)
    centerY = int(position[1] + cellSize / 2)


    if state == PlayerEnum.P1.value:
        pygame.draw.circle(screen, (255, 255, 255), (centerX, centerY), 5)
        pygame.draw.circle(screen, (0, 0, 0), (centerX, centerY), 4)
    elif state == PlayerEnum.P2.value:
        pygame.draw.circle(screen, (0, 0, 0), (centerX, centerY), 5)
        pygame.draw.circle(screen, (255, 255, 255), (centerX, centerY), 4)



def drawListOfColors(screen, statingPosition, allLColors, legalColors):
    gap = 6
    boxSize = 40
    legalRects = []
    for idx, c in enumerate(allLColors):
        x = statingPosition[0] + idx * (boxSize + gap)
        y = statingPosition[1]
        rgb = COLOR_MAP[Colors(c)]
        colorRect = pygame.Rect(x, y, boxSize, boxSize)
        pygame.draw.rect(screen, rgb, colorRect)

        if c not in legalColors:
            pygame.draw.line(screen, (0, 0, 0), (x+5, y+5), (x + boxSize-5, y + boxSize-5), 2)
            pygame.draw.line(screen, (0, 0, 0), (x+boxSize-5, y+5), (x+5, y + boxSize-5), 2)
        else:
            legalRects.append((colorRect, c))

    return legalRects

def DrawSaveButton(screen):
    buttonRect = pygame.Rect(520, 660, 100, 40)
    pygame.draw.rect(screen, (180, 180, 180), buttonRect)
    pygame.draw.rect(screen, (0, 0, 0), buttonRect, 2)

    font = pygame.font.SysFont("Arial", 20, bold=True)
    text = font.render("SAVE", True, (0, 0, 0))
    screen.blit(text, text.get_rect(center=buttonRect.center))

    return buttonRect


canvasSize = 640
screenSizeX = 640
screenSizeY = 740
startPosition = (0, 0)
screen = None


def runBoard(game, board, playerList):
    global screen

    pygame.init()
    screen = pygame.display.set_mode((screenSizeX, screenSizeY))
    running = True
    winner = None
    legalRects = []
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if saveRect and saveRect.collidepoint(event.pos):
                    game.SaveGame(playerList[0].id)
                
                elif not isinstance(playerList[0], Bot):
                  for rect, c in legalRects:
                      if rect.collidepoint(event.pos):
                              playerList[0].play(c, playerList[1])
                              playerList.reverse()
                              print(f'Igra player {playerList[0].id}')
                              print(c)

        screen.fill((255, 255, 255))


        drawGrid(board, canvasSize, (0, 0))
        # allowedColorChoices, hashOfCells = board.legalMoves(playerList[0])
        allowedColorChoices = board.legalMoves(playerList[0])

        #player naredni nema vazeci potez vise zato je izgubio
        if isinstance(playerList[0], Bot) and len(allowedColorChoices) > 0:
            botMove = playerList[0].chooseMove(board)
            if botMove is not None:
                playerList[0].play(botMove, playerList[1])
                playerList.reverse()
                allowedColorChoices = board.legalMoves(playerList[0])

        if len(allowedColorChoices) == 0:
            if playerList[0].numberOfOccupiedCells > playerList[1].numberOfOccupiedCells:
                winner = playerList[0].id
                print(f"Player {playerList[0].id} has won!")
            elif playerList[1].numberOfOccupiedCells > playerList[0].numberOfOccupiedCells:
                winner = playerList[1].id
                print(f"Player {playerList[1].id} has won!")
            else:
                print("Draw!")
            running = False
            break

        # #player naredni nema vise zauzetih polja jer ga drugi player pojeo
        if(playerList[0].numberOfOccupiedCells == 0):
            winner = playerList[1].id
            print(f"Player {winner} has won!")
            running = False
            break


        legalRects = drawListOfColors(screen, (10, 660), board.colorsForBoard, allowedColorChoices)
        saveRect = DrawSaveButton(screen)
        pygame.display.flip()

        pass

    pygame.quit()
    if winner is not None:
        runWinner(winner)
