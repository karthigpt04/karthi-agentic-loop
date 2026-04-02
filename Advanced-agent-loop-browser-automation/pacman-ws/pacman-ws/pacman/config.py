# Configuration constants for the Pac-Man game

# Board dimensions
BOARD_WIDTH = 21
BOARD_HEIGHT = 21

# Screen dimensions (excluding score line)
SCREEN_HEIGHT = 22  # 21 for board + 1 for score line
SCREEN_WIDTH = 21   # board width

# Game settings
GINIT_GG_SPEED = 0.1  # Ghost ghost movement interval (seconds)
GINIT_PC_SPEED = 0.05  # Pacman movement interval (seconds)

# Colors (curses color pairs)
COLOR_DEFAULT = 1
COLOR_WALL = 2
COLOR_DOT = 3
COLOR_PC = 4
COLOR_GG = 5

# Key mappings
KEY_QUIT = 'q'
KEY_UP = 'up'
KEY_DOWN = 'down'
KEY_LEFT = 'left'
KEY_RIGHT = 'right'

# Score values
POINTS_PER_DOT = 10
POINTS_PER_GOSS_CAUGHT = 50
