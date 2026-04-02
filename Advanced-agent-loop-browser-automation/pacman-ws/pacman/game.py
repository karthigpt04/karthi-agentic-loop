import curses
from .pacman import Pacman
from .ghost import Ghost
from .board import Board
from .config import TICK_MS, NUM_GHOSTS

class Game:
    def __init__(self):
        self.board = Board()
        self.pacman = Pacman(1, 1)
        self.ghosts = [Ghost(5, 5), Ghost(5, 7)]
        self.score = 0
        self._is_over = False

    @property
    def is_over(self):
        return self._is_over

    @property
    def score(self):
        return self._score

    @score.setter
    def score(self, value):
        self._score = value
    def tick(self):
        pass
