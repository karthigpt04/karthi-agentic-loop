class Pacman:
    def __init__(self, row, col):
        self.row = row
        self.col = col

    @property
    def position(self):
        return (self.row, self.col)

    def move(self, direction, board):
        dr, dc = 0, 0
        if direction == 'up':
            dr = -1
        elif direction == 'down':
            dr = 1
        elif direction == 'left':
            dc = -1
        elif direction == 'right':
            dc = 1
        new_row = self.row + dr
        new_col = self.col + dc
        if board.in_bounds(new_row, new_col) and not board.is_wall(new_row, new_col):
            self.row = new_row
            self.col = new_col