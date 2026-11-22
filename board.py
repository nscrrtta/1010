from constants import N


Square = tuple[int, int]
Squares = set[Square]


class Board:

    def reset(self):
        self.board = [[0 for _ in range(N)] for _ in range(N)]

    def get(self, row: int, col: int) -> int:
        return self.board[row][col]

    def set(self, row: int, col: int, i: int):
        self.board[row][col] = i

    def full_lines(self) -> tuple[Squares, int]:
        """Return the squares in full rows/columns, and the number of full rows/columns."""
        squares = set()
        num_lines = 0

        for row in range(N):
            if all(self.occupied(row, col) for col in range(N)):
                squares.update((row, col) for col in range(N))
                num_lines += 1

        for col in range(N):
            if all(self.occupied(row, col) for row in range(N)):
                squares.update((row, col) for row in range(N))
                num_lines += 1

        return squares, num_lines

    def clear(self, squares: Squares):
        for row, col in squares:
            self.board[row][col] = 0

    def out_of_bounds(self, row: int, col: int) -> bool:
        return row < 0 or row >= N or col < 0 or col >= N

    def occupied(self, row: int, col: int) -> bool:
        return self.board[row][col] != 0

    def invalid(self, row: int, col: int) -> bool:
        return self.out_of_bounds(row, col) or self.occupied(row, col)
