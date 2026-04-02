"""Ghost NPC class."""

from .config import BOARD_WIDTH, BOARD_HEIGHT


class Ghost:
    """Ghost that moves around the board."""

    def __init__(self, row, col):
        self.row = row
        self.col = col

    def move(self, board):
        """Move the ghost in a random valid direction."""
        if not hasattr(self, '_direction') or self._direction is None:
            self._direction = self._get_random_direction(board)

        # Try to move in the current direction
        new_row = self.row + self._direction[0]
        new_col = self.col + self._direction[1]

        if board.in_bounds(new_row, new_col) and not board.is_wall(new_row, new_col):
            self.row = new_row
            self.col = new_col
        else:
            # Change direction and try again
            self._direction = self._get_random_direction(board)

    def _get_random_direction(self, board):
        """Get a random valid direction."""
        import random
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        valid_directions = []
        for dr, dc in directions:
            new_row = self.row + dr
            new_col = self.col + dc
            if board.in_bounds(new_row, new_col) and not board.is_wall(new_row, new_col):
                valid_directions.append((dr, dc))
        if valid_directions:
            return random.choice(valid_directions)
        return (0, 0)  # Stay in place if no valid moves

    @property
    def position(self):
        """Return the current position as a tuple."""
        return (self.row, self.col)

    def __eq__(self, other):
        if not isinstance(other, Ghost):
            return False
        return self.row == other.row and self.col == other.col

    def __hash__(self):
        return hash((self.row, self.col))
