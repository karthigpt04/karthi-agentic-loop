import curses
from .config import BOARD_WIDTH, BOARD_HEIGHT

# Simple 21x21 maze layout
_BOARD_LAYOUT = [
    "#######################",
    "#.....#.....#.....#.....#",
    "#.####.######.####.######.#",
    "#.##.#.....#.....#.....#.#",
    "#.##.######.######.######.#",
    "#..#.....#.....#.....#..#.",
    "#####.######.#####.#####.",
    "#.....#.....#.....#.....#.",
    "#####.#######.#######.#####",
    "#.#.....#.....#.....#.#.#",
    "#.#.####.#.####.#.####.#.#",
    "#.#.#..#.#.....#.#..#.#.#.#",
    "#.#.#.##.######.##.##.#.#.#",
    "#.#.#..#.#.....#.#..#.#.#.#.#",
    "#.#########.######.########.#",
    "#.......................#",
    "#.#######.#######.#######.#",
    "#.#.#.#.#.#.#.#.#.#.#.#.#.#.#",
    "#.#.#.#.#.#.#.#.#.#.#.#.#.#.#",
    "#.#.#.#.#.#.#.#.#.#.#.#.#.#.#",
    "#.#.#.#.#.#.#.#.#.#.#.#.#.#.#",
    "#.......................#",
    "#######################"
]

class Board:
    def __init__(self):
        self.layout = _BOARD_LAYOUT
        self.width = BOARD_WIDTH
        self.height = BOARD_HEIGHT
        self._dot_count = sum(row.count('.') for row in self.layout)

    def in_bounds(self, row, col):
        return 0 <= row < self.height and 0 <= col < self.width

    def is_wall(self, row, col):
        return self.layout[row][col] == '#'

    def dot_count(self):
        return self._dot_count

    def render(self, stdscr, pacman, ghosts, score):
        try:
            for r, row in enumerate(self.layout):
                for c, ch in enumerate(row):
                    try:
                        if ch == '#':
                            stdscr.addch(r+1, c+1, ch)
                        elif ch == '.':
                            stdscr.addch(r+1, c+1, ch)
                        else:
                            stdscr.addch(r+1, c+1, ' ')
                    except curses.error:
                        pass
            try:
                stdscr.addstr(0, 0, f"Score: {score}")
            except curses.error:
                pass
        except Exception:
            pass
