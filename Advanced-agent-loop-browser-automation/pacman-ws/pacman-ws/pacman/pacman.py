"""Pacman player class."""

from .config import BOARD_WIDTH, BOARD_HEIGHT

class Pacman:
    """Pacman player that moves around the board."""

    def __init__(self, row=1, col=1):
        self.row = row
        self.col = col

    def move(self, direction, board):
        """
        Move Pacman in the given direction if possible.

        Args:
            direction: One of 'up', 'down', 'left', 'right'
            board: Board instance to check bounds and walls
        """
        if direction == 'up':
            new_row, new_col = self.row - 1, self.col
        elif direction == 'down':
            new_row, new_col = self.row + 1, self.col
        elif direction == 'left':
            new_row, new_col = self.row, self.col - 1
        elif direction == 'right':
            new_row, new_col = self.row, self.col + 1
        else:
            return  # Unknown direction

        # Check if the new position is valid (in bounds and not a wall)
        if board.in_bounds(new_row, new_col) and not board.is_wall(new_row, new_col):
            self.row = new_row
            self.col = new_col

    @property
    def position(self):
        """Return current position as a tuple."""
        return (self.row, self.col)
