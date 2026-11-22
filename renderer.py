from constants import *
from piece import Piece
from game import Game
import pygame


Colour = tuple[int, int, int]


class GameRenderer:

    def __init__(self, window: pygame.Surface, game: Game):
        self.window = window
        self.game = game

        # Static
        self.game_over_text  = Text('Game Over!', center=GAME_OVER_CENTER)

        # Dynamic
        self.high_score_text = Text('', center=HIGH_SCORE_CENTER)
        self.curr_score_text = Text('', center=CURR_SCORE_CENTER)

    def draw(self):
        self.window.fill(BG_COLOUR)
        self._draw_text()
        self._draw_board()
        self._draw_pieces()
        self._draw_animation()

    def _draw_text(self):
        if self.game.game_over:
            self.game_over_text.draw(self.window)

        self.high_score_text.set(f'High Score: {self.game.high_score}')
        self.high_score_text.draw(self.window)

        self.curr_score_text.set(f'Score: {self.game.curr_score}')
        self.curr_score_text.draw(self.window)

    def _draw_board(self):
        for row in range(N):
            for col in range(N):
                left = col * SQUARE_SIZE + LEFT_EDGE
                top  = row * SQUARE_SIZE + TOP_EDGE
                colour = COLOURS[self.game.board.get(row, col)]
                self._draw_square(left, top, SQUARE_SIZE, colour)

    def _draw_pieces(self):
        # Draw the held piece last, so it's on top
        held_piece = self.game.held_piece
        for piece in self.game.pieces:
            if piece is not held_piece:
                self._draw_piece(piece)
        if held_piece:
            self._draw_piece(held_piece)

    def _draw_piece(self, piece: Piece):
        for row, col in piece.squares:
            left = piece.x + col * SQUARE_SIZE
            top  = piece.y + row * SQUARE_SIZE
            self._draw_square(left, top, piece.size, piece.colour)

    def _draw_animation(self):
        animation = self.game.animation
        if not animation.active:
            return

        for ring, size in zip(animation.rings, animation.sizes):
            if size == 0:
                continue

            for (row, col), value in ring:
                left = col * SQUARE_SIZE + LEFT_EDGE
                top  = row * SQUARE_SIZE + TOP_EDGE
                self._draw_square(left, top, size, COLOURS[value])

    def _draw_square(self, left: int, top: int, size: int, colour: Colour):
        """Draw a square of the given size, centered in the grid square at (left, top)."""
        offset = (SQUARE_SIZE - size) // 2
        rect = pygame.Rect(left + offset + 1, top + offset + 1, size - 2, size - 2)
        pygame.draw.rect(self.window, colour, rect, border_radius=3)


class Text:

    def __init__(self, text: str, **rect_kwargs):
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.rect_kwargs = rect_kwargs
        self.text = None
        self.set(text)

    def set(self, text: str):
        if text == self.text:
            return
        self.text = text
        self.surface = self.font.render(text, True, TEXT_COLOUR)
        self.rect = self.surface.get_rect(**self.rect_kwargs)

    def draw(self, window: pygame.Surface):
        window.blit(self.surface, self.rect)
