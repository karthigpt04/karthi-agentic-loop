from unittest.mock import MagicMock
from pacman.game import Game

 g = Game()

 stdscr = MagicMock()

 def addch_strict(row, col, ch):
     if row >= 23 and col >= 79:
         raise Exception('add_wch() returned ERR')
 stdscr.addch.side_effect = addch_strict

 try:
     g.board.render(stdscr, g.pacman, g.ghosts, g.score)
     print('render OK')
 except Exception as e:
     raise AssertionError(f'render crashed: {e}')