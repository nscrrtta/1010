from constants import N, SQUARE_SIZE, SHRINK_STEP
from board import Board, Square, Squares


# row, col, value of board[row][col]
RingSquare = tuple[Square, int]
Ring = list[RingSquare]


class Animation:
    """This class is used to animate rows / columns being cleared."""

    def __init__(self):
        # self.rings[i] = a list of squares on the perimeter of a square
        # with side length 2*i + 1, centered on the square
        # the mouse was over when the piece was placed.
        self.rings: list[Ring] = []

        # self.sizes[i] = size of all squares in self.rings[i]
        self.sizes = [0] * N

    @property
    def active(self) -> bool:
        return self.sizes[-1] > 0

    def build_rings(self, center: Square, squares: Squares, board: Board):
        self.sizes = [SQUARE_SIZE] * N
        self.rings.clear()

        row, col = center
        for i in range(N):
            ring = []
            for rw in range(row - i, row + i + 1):
                if rw < 0 or rw >= N:
                    continue

                # Only consider coordinates on the perimeter
                columns = range(col - i, col + i + 1)
                if row - i < rw < row + i:
                    columns = col - i, col + i

                for cl in columns:
                    square = (rw, cl)
                    if square in squares:
                        ring.append((square, board.get(rw, cl)))

            self.rings.append(ring)

    def update(self):
        """Shrink the rings one after another, starting from the center."""
        if not self.active:
            return

        for i, size in enumerate(self.sizes):
            if size == 0:
                continue
            if i == 0 or self.sizes[i - 1] == 0:
                self.sizes[i] = max(0, size - SHRINK_STEP)
