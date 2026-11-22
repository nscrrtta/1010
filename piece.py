from constants import N, SQUARE_SIZE, GROW_STEP, SHAPES, COLOURS
from board import Board
import random


class Piece:

    def __init__(self):
        self.index = random.randint(1, 9)
        self.colour = COLOURS[self.index]
        shape = SHAPES[self.index]

        # Rotate shape a random number of quarter turns
        for _ in range(random.randint(0, 3)):
            shape = list(zip(*shape[::-1]))

        self.height = len(shape)
        self.width = len(shape[0])

        self.squares = [(row, col)
            for row in range(self.height)
            for col in range(self.width)
            if shape[row][col] == 1
        ]

        # Top-left pixel position of this piece's spot in the tray
        self.home_x = self.home_y = 0
        # Current top-left pixel position (follows the mouse while held)
        self.x = self.y = 0
        # Offset from the mouse to the top-left of the piece while held
        self.grab_dx = self.grab_dy = 0
        # For "growing" animation
        self.size = 0

    def set_home(self, x: int, y: int):
        self.home_x, self.home_y = x, y
        self.return_home()

    def return_home(self):
        self.x, self.y = self.home_x, self.home_y

    def contains_point(self, x: int, y: int) -> bool:
        for row, col in self.squares:
            left = self.x + col * SQUARE_SIZE
            top  = self.y + row * SQUARE_SIZE

            if left < x < left + SQUARE_SIZE and top < y < top + SQUARE_SIZE:
                return True
        return False

    def pick_up(self, x: int, y: int):
        self.grab_dx = self.x - x
        self.grab_dy = self.y - y

    def follow_mouse(self, x: int, y: int):
        self.x = x + self.grab_dx
        self.y = y + self.grab_dy

    def can_fit_somewhere(self, board: Board) -> bool:
        for row in range(N - self.height + 1):
            for col in range(N - self.width + 1):
                if self.fits_here(row, col, board):
                    return True
        return False

    def fits_here(self, r: int, c: int, board: Board) -> bool:
        for row, col in self.squares:
            if board.invalid(row + r, col + c):
                return False
        return True

    def grow(self):
        if self.size < SQUARE_SIZE:
            self.size = min(self.size + GROW_STEP, SQUARE_SIZE)
