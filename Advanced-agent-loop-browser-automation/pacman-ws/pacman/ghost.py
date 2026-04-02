import random
from .board import Board

class Ghost:
    def __init__(self, row, col):
        self.row = row
        self.col = col

    @property
    def position(self):
        return (self.row, self.col)

    def move(self, board: Board):
        # Get possible directions
        moves = []
        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            nr, nc = self.row + dr, self.col + dc
            if board.in_bounds(nr, nc) and not board.is_wall(nr, nc):
                moves.append((dr, dc))
        if not moves:
            return
        dr, dc = random.choice(moves)
        self.row += dr
        self.col += dc