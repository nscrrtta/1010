from animation import Animation
from constants import *
from piece import Piece
from board import Board
import pygame
import random


class Game:

    def __init__(self):
        self.board = Board()
        self.animation = Animation()

        self.curr_score = 0
        self.high_score = self._load_high_score()

        self._new_game()

        for piece in self.pieces:
            piece.size = SQUARE_SIZE

    def _new_game(self):
        self.game_over = False

        self._save_high_score()
        self.curr_score = 0

        self.board.reset()
        self.held_piece: Piece | None = None
        self._create_new_pieces()

    def on_quit(self):
        self._save_high_score()

    def handle_event(self, event: pygame.event.Event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_n:
            self._new_game()
        elif self.game_over:
            return
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == pygame.BUTTON_LEFT:
            self._pick_up_piece(*event.pos)
        elif self.held_piece is None:
            return
        elif event.type == pygame.MOUSEBUTTONUP and event.button == pygame.BUTTON_LEFT:
            self._place_held_piece(*event.pos)
        elif event.type == pygame.MOUSEMOTION:
            self.held_piece.follow_mouse(*event.pos)

    def update(self):
        """Advance animations by one frame."""
        for piece in self.pieces:
            piece.grow()
        self.animation.update()

    def _create_new_pieces(self):
        # Ensure at least one new piece can fit on board
        p1 = Piece()
        while not p1.can_fit_somewhere(self.board):
            p1 = Piece()

        self.pieces = [p1, Piece(), Piece()]
        random.shuffle(self.pieces)

        # The middle piece is centered in the window. The outer pieces are
        # centered in the gaps between the middle piece and the window edges.
        p1, p2, p3 = self.pieces
        x2 = (WINDOW_WIDTH - p2.width * SQUARE_SIZE) // 2
        x1 = (x2 - p1.width * SQUARE_SIZE) // 2
        x3 = (x2 + p2.width * SQUARE_SIZE + WINDOW_WIDTH - p3.width * SQUARE_SIZE) // 2

        for piece, x in zip(self.pieces, [x1, x2, x3]):
            piece.set_home(x, TRAY_TOP)

    def _pick_up_piece(self, mx: int, my: int):
        self.held_piece = None
        for piece in self.pieces:
            if piece.contains_point(mx, my):
                piece.pick_up(mx, my)
                self.held_piece = piece
                break

    def _place_held_piece(self, mx: int, my: int):
        piece = self.held_piece
        self.held_piece = None
        piece.follow_mouse(mx, my)

        # Board square the top-left square of the piece is over
        r = (piece.y + SQUARE_SIZE // 2 - TOP_EDGE) // SQUARE_SIZE
        c = (piece.x + SQUARE_SIZE // 2 - LEFT_EDGE) // SQUARE_SIZE

        if not piece.fits_here(r, c, self.board):
            piece.return_home()
            return

        for row, col in piece.squares:
            self.board.set(row + r, col + c, piece.index)
            self.curr_score += 1

        self._clear_full_lines(mx, my)
        self.pieces.remove(piece)

        if not self.pieces:
            self._create_new_pieces()
            return

        # Check if game over
        self.game_over = True
        for piece in self.pieces:
            if piece.can_fit_somewhere(self.board):
                self.game_over = False
                break

    def _clear_full_lines(self, mx: int, my: int):
        squares, n = self.board.full_lines()
        if not squares:
            return

        self.curr_score += 5 * n * (n + 1)

        # Animation is centered on the square under the mouse.
        # Prepare animation before clearing the board.
        row = (my - TOP_EDGE) // SQUARE_SIZE
        col = (mx - LEFT_EDGE) // SQUARE_SIZE
        self.animation.build_rings((row, col), squares, self.board)

        self.board.clear(squares)

    def _load_high_score(self) -> int:
        try:
            return int(HIGH_SCORE_FILE.read_text())
        except (ValueError, FileNotFoundError):
            return 0

    def _save_high_score(self):
        """Save the current score if it beats the high score."""
        if self.curr_score > self.high_score:
            self.high_score = self.curr_score
            HIGH_SCORE_FILE.write_text(str(self.high_score))
