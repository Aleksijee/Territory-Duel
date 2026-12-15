import os
import pygame
import json

SCREEN_WIDTH = 640
SCREEN_HEIGHT = 640

boardSize = 10
numberOfColors = 6
playerType = "human"
startingPlayer = 1
savedFile = None

font = None
background = None
humanSelected = None
humanNotSelected = None
robotSelected = None
robotNotSelected = None
playSelected = None
playNotSelected = None

ASSETS = os.path.join(os.path.dirname(__file__), "Assets")

humanRect = pygame.Rect(210, 124, 88, 88)
robotRect = pygame.Rect(342, 124, 88, 88)
playRect = pygame.Rect(170, 536, 300, 54)
loadRect = pygame.Rect(170, 596, 300, 40)

boardMinus = pygame.Rect(184, 292, 56, 48)
boardPlus = pygame.Rect(400, 292, 56, 48)

colorsMinus = pygame.Rect(184, 412, 56, 48)
colorsPlus = pygame.Rect(400, 412, 56, 48)

def initMenu():
    global font
    global background, humanSelected, humanNotSelected
    global robotSelected, robotNotSelected, playSelected, playNotSelected

    font = pygame.font.SysFont("Cambria", 24, bold=True)
    rawBackground = pygame.image.load(os.path.join(ASSETS, "spr_Background.png")).convert()
    background = pygame.transform.scale(rawBackground, (SCREEN_WIDTH, SCREEN_HEIGHT))

    humanSelected = pygame.transform.scale(
        pygame.image.load(os.path.join(ASSETS, "spr_HumanSelected.png")).convert_alpha(),
        (humanRect.width, humanRect.height),
    )
    humanNotSelected = pygame.transform.scale(
        pygame.image.load(os.path.join(ASSETS, "spr_HumanNotSelected.png")).convert_alpha(),
        (humanRect.width, humanRect.height),
    )

    robotSelected = pygame.transform.scale(
        pygame.image.load(os.path.join(ASSETS, "spr_RobotSelected.png")).convert_alpha(),
        (robotRect.width, robotRect.height),
    )
    robotNotSelected = pygame.transform.scale(
        pygame.image.load(os.path.join(ASSETS, "spr_RobotNotSelected.png")).convert_alpha(),
        (robotRect.width, robotRect.height),
    )

    playSelected = pygame.transform.scale(
        pygame.image.load(os.path.join(ASSETS, "spr_PlaySelected.png")).convert_alpha(),
        (playRect.width, playRect.height),
    )
    playNotSelected = pygame.transform.scale(
        pygame.image.load(os.path.join(ASSETS, "spr_PlayNotSelected.png")).convert_alpha(),
        (playRect.width, playRect.height),
    )
 



def drawText(screen, text, textFont, position, color=(0, 0, 0)):
    surface = textFont.render(str(text), True, color)
    rect = surface.get_rect(center=position)
    screen.blit(surface, rect)


def drawMenu(screen, mousePosition):
    screen.fill((20, 20, 28))

    screen.blit(background, (0, 0))

    screen.blit(humanSelected if playerType == "human" else humanNotSelected, humanRect)
    screen.blit(robotSelected if playerType == "robot" else robotNotSelected, robotRect)

    drawText(screen, "BOARD SIZE", font, (320, 256))
    drawText(screen, "-", font, boardMinus.center)
    drawText(screen, f"{boardSize} x {boardSize}", font, (320, 316))
    drawText(screen, "+", font, boardPlus.center)

    drawText(screen, "NUMBER OF COLORS", font, (320, 376))
    drawText(screen, "-", font, colorsMinus.center)
    drawText(screen, numberOfColors, font, (320, 436))
    drawText(screen, "+", font, colorsPlus.center)
    drawText(screen, "LOAD", font, loadRect.center)

    screen.blit(playSelected if playRect.collidepoint(mousePosition) else playNotSelected, playRect)


def handleClick(position):
    global boardSize, numberOfColors, playerType, savedFile

    if humanRect.collidepoint(position):
        playerType = "human"
    elif robotRect.collidepoint(position):
        playerType = "robot"
    elif boardMinus.collidepoint(position):
        if boardSize > 2:
            boardSize -= 1
    elif boardPlus.collidepoint(position):
        if boardSize < 30:
            boardSize += 1
    elif colorsMinus.collidepoint(position):
        if numberOfColors > 2:
            numberOfColors -= 1
    elif colorsPlus.collidepoint(position):
        if numberOfColors < 15:
            numberOfColors += 1
    elif playRect.collidepoint(position):
        return True
    elif loadRect.collidepoint(position):
        with open("save.json", "r", encoding="utf-8") as file:
            savedFile = json.load(file)

        print(savedFile)
        print(type(savedFile))
        print("LOAD")
        return True
        
    return False