from pathlib import Path


WINDOW_WIDTH = 666
WINDOW_HEIGHT = 700

SQUARE_SIZE = 35

# Board is N x N squares
N = 10

# Distance from left edge of window to board
LEFT_EDGE = (WINDOW_WIDTH - N * SQUARE_SIZE) // 2

# Distance from top edge of window to board
TOP_EDGE = 135

# Distance from top edge of window to the
# pieces waiting to be placed
TRAY_TOP = 510

# Where text is rendered
GAME_OVER_CENTER  = WINDOW_WIDTH // 2, 30
HIGH_SCORE_CENTER = WINDOW_WIDTH // 2, 70
CURR_SCORE_CENTER = WINDOW_WIDTH // 2, 110

FONT_SIZE = 40

# Pixels per frame a new piece grows by
GROW_STEP = 2

# Pixels per frame a cleared square shrinks by
SHRINK_STEP = 8

HIGH_SCORE_FILE = Path(__file__).parent / 'highscore.txt'

FPS = 60

BG_COLOUR   = (50, 50, 50)
TEXT_COLOUR = (255, 255, 255)

SHAPES = {
    # 1x1 square
    1: [[1]],

    # 2x2 square
    2: [[1,1],
        [1,1]],

    # 3x3 square
    3: [[1,1,1],
        [1,1,1],
        [1,1,1]],

    # 1x2 line
    4: [[1,1]],

    # 1x3 line
    5: [[1,1,1]],

    # 1x4 line
    6: [[1,1,1,1]],

    # 1x5 line
    7: [[1,1,1,1,1]],

    # small L
    8: [[1,0],
        [1,1]],

    # large L
    9: [[1,0,0],
        [1,0,0],
        [1,1,1]]
}

COLOURS = {
    # empty square
    0: (120,120,120),

    # square 1
    1: (115,120,180),

    # square 2
    2: (178,226,100),

    # square 3
    3: (123,212,181),

    # line 2
    4: (252,198,54),

    # line 3
    5: (229,154,80),

    # line 4
    6: (232,101,129),

    # line 5
    7: (218,97,82),

    # small L
    8: (112,211,139),

    # large L
    9: (101,183,216)
}
