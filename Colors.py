from enum import Enum


class Colors(Enum):

    RED = 1
    GREEN = 2
    BLUE = 3
    ORANGE = 4
    YELLOW = 5
    PURPLE = 6
    PINK = 7
    CYAN = 8
    BROWN = 9
    GRAY_DARK = 10
    OLIVE_GREEN = 11
    GRAY_LIGHT = 12
    NAVY_BLUE = 13
    CORAL = 14
    VIOLET = 15
        

COLOR_MAP = {
    Colors.RED: (255, 0, 0),
    Colors.GREEN: (0, 255, 0),
    Colors.BLUE: (0, 0, 255),
    Colors.ORANGE: (255, 165, 0),
    Colors.YELLOW: (255, 255, 0),
    Colors.PURPLE: (128, 0, 128),
    Colors.PINK: (255, 105, 180),
    Colors.CYAN: (0, 255, 255),
    Colors.BROWN: (139, 69, 19),
    Colors.GRAY_DARK: (80, 80, 80),
    Colors.OLIVE_GREEN: (107, 142, 35),
    Colors.GRAY_LIGHT: (200, 200, 200),
    Colors.NAVY_BLUE: (0, 0, 128),
    Colors.CORAL: (255, 127, 80),
    Colors.VIOLET: (238, 130, 238)
}
