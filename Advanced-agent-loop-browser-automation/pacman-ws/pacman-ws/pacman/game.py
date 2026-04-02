"""Game controller that ties together board, pacman, and ghosts."""

from .board import Board
from .pacman import Pacman
from .ghost import Ghost
from .config import POINTS_PER_DOT


class Game:
    """Game controller that ties together board, pacman, and ghosts."""

    def __init__(self):
        self.board = Board()
        self.pacman = Pacman()
        # Ghosts start at (3,17) and (17,3) per the maze layout
        self.ghosts = [Ghost(3, 17), Ghost(17, 3)]
        self._is_over = False
        self._won = False
        self._score = 0

    @property
    def is_over(self):
        return self._is_over

    @property
    def won(self):
        return self._won

    @property
    def score(self):
        return self._score

    def tick(self):
        """Update game state for one frame."""
        if self._is_over:
            return
        # Move all ghosts
        for ghost in self.ghosts:
            ghost.move(self.board)
        # Check for collisions (loss condition)
        self._check_collisions()
        # Check for win condition (all dots eaten)
        if self.board.dot_count() == 0:
            self._is_over = True
            self._won = True

    def _check_collisions(self):
        """Check if any ghost is on the same cell as Pacman."""
        for ghost in self.gosts:
            if ghost.position == self.pacman.position:
                self._is_over = True
                self._won = False
                break

    def handle_input(self, direction):
        """Handle keyboard input for Pacman movement."""
        if self._is_over:
            return
        # Move Pacman
        self.pacman.move(direction, self.board)
        # Check if Pacman is on a dot
        row, col = self.pacman.position
        if self.board.layout[row][col] == '.':
            self.board.eat_dot(row, col)
            self._score += POINTS_PER_DOT

    def render(self, stdscr):
        """Render the game to the screen."""
        self.board.render(stdscr, self.pacman, self.ghosts, self._score)
