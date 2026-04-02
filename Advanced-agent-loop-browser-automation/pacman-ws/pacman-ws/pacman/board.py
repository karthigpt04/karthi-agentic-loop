import curses

# 21x21 maze layout (BUG 1 fixed: proper dimensions)
_BOARD_LAYOUT = [
    "#####################",
    "#........#...#......#",
    "#.###.##.#.#.#.####.#",
    "#.#...#........#....#",
    "#.#.###.#####.##.##.#",
    "#.#.#...#...#.#...#.#",
    "#...#.###.#.#.#.###.#",
    "###.#.#...#.#.#.#...#",
    "#...#.#.###.#.#.#.#.#",
    "#.###.#.#...#.#.#.#.#",
    "#.....#.#.###.#.#.#.#",
    "#.###.#.#.#...#.#.#.#",
    "#.#...#.#.#.###.#.#.#",
    "#.#.###.#.#.....#.#.#",
    "#.#.....#.#######.#.#",
    "#.#######.#.......#.#",
    "#.........#.#######.#",
    "#.#######.#.........#",
    "#.#.......#.#######.#",
    "#...#############...#",
    "#####################",
]

# Constants
BOARD_HEIGHT = 21
BOARD_WIDTH = 21


class Board:
    """Represents the game board and manages the maze layout."""

    def __init__(self):
        # Verify dimensions (BUG 1: ensure 21x21)
        assert len(_BOARD_LAYOUT) == BOARD_HEIGHT, f"Expected {BOARD_HEIGHT} rows, got {len(_BOARD_LAYOUT)}"
        assert all(len(row) == BOARD_WIDTH for row in _BOARD_LAYOUT), "Not all rows are 21 chars"

        # BUG 2: Convert immutable strings to mutable list of lists
        self.layout = [list(row) for row in _BOARD_LAYOUT]

        # Count dots (BUG 3: compute initial dot count)
        self._dot_count = sum(row.count('.') for row in self.layout)

    def in_bounds(self, row, col):
        """Check if a position is within the board."""
        return 0 <= row < BOARD_HEIGHT and 0 <= col < BOARD_WIDTH

    def is_wall(self, row, col):
        """Check if a cell is a wall."""
        if not self.in_bounds(row, col):
            return True
        return self.layout[row][col] == '#'

    def is_dot(self, row, col):
        """Check if a cell has a dot."""
        if not self.in_bounds(row, col):
            return False
        return self.layout[row][col] == '.'

    def dot_count(self):
        """Return the current number of dots remaining."""
        return self._dot_count

    # BUG 3: Add eat_dot method that decrements _dot_count
    def eat_dot(self, row, col):
        """Eat a dot at the given position, updating the layout and count."""
        if self.layout[row][col] == '.':
            self.layout[row][col] = ' '
            self._dot_count -= 1

    # BUG 4: Update render() to draw Pacman (@) and ghosts (G)
    def render(self, stdscr, pacman, ghosts, score):
        """Render the board, Pacman, and ghosts to the screen."""
        # Draw score line
        try:
            stdscr.addstr(0, 0, f"Score: {score}")
        except curses.error:
            pass

        # Draw board cells
        for r, row in enumerate(self.layout):
            for c, ch in enumerate(row):
                try:
                    stdscr.addch(r + 1, c + 1, ord(ch))
                except curses.error:
                    pass

        # Draw ghosts first (so Pacman is visible on top)
        for ghost in ghosts:
            try:
                stdscr.addch(ghost.row + 1, ghost.col + 1, ord('G'))
            except curses.error:
                pass

        # Draw Pacman
        try:
            stdscr.addch(pacman.row + 1, pacman.col + 1, ord('@'))
        except curses.error:
            pass
