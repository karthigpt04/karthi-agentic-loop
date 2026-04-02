from pacman.game import Game
from pacman.board import Board
from pacman.pacman import Pacman
from pacman.ghost import Ghost
from pacman.config import BOARD_WIDTH, BOARD_HEIGHT, POINTS_PER_DOT, NUM_GHOSTS

# Basic sanity checks
assert BOARD_WIDTH == 21
assert BOARD_HEIGHT == 21
assert POINTS_PER_DOT == 10
assert NUM_GHOSTS == 2

# Instantiate core objects
board = Board()
pacman = Pacman(10, 10)
ghosts = [Ghost(5, 5), Ghost(5, 7)]
game = Game()
# Ensure Game has required attributes
assert hasattr(game, 'score')
assert hasattr(game, 'is_over')
assert callable(game.tick)

# Verify board properties
assert board.in_bounds(1, 1)
assert board.is_wall(0, 0)
assert board.dot_count() > 0

# Simple movement test (ensure no exception)
try:
    pacman.move('UP', board)
except Exception as e:
    raise AssertionError(f'Pac-Man move failed: {e}')

# Simple ghost movement test
try:
    ghosts[0].move(board)
except Exception as e:
    raise AssertionError(f'Ghost move failed: {e}')

# Render test using mock to ensure no crash
import unittest.mock as mock
stdscr = mock.Mock()

def addch_strict(row, col, ch):
    if row >= 23 and col >= 79:
        raise Exception('add_wch() returned ERR')
stdscr.addch.side_effect = addch_strict

try:
    game.board.render(stdscr, pacman, ghosts, game.score)
except Exception as e:
    raise AssertionError(f'Render crashed: {e}')

print('SMOKE OK')
