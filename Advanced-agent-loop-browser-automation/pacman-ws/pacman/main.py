import curses
from .game import Game
from .config import TICK_MS

def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.timeout(TICK_MS)
    
    game = Game()
    
    while not game.is_over:
        stdscr.clear()
        game.board.render(stdscr, game.pacman, game.ghosts, game.score)
        stdscr.addstr(0, 0, f"Score: {game.score}")
        stdscr.refresh()
        
        key = stdscr.getch()
        if key in [ord('q'), ord('Q')]:
            break
        elif key in [curses.KEY_UP, ord('w'), ord('W')]:
            game.handle_input('up')
        elif key in [curses.KEY_DOWN, ord('s'), ord('S')]:
            game.handle_input('down')
        elif key in [curses.KEY_LEFT, ord('a'), ord('A')]:
            game.handle_input('left')
        elif key in [curses.KEY_RIGHT, ord('d'), ord('D')]:
            game.handle_input('right')
        
        game.tick()
    
    stdscr.clear()
    stdscr.addstr(5, 5, "GAME OVER" if game.is_over else "YOU WIN")
    stdscr.addstr(6, 5, f"Final Score: {game.score}")
    stdscr.addstr(8, 5, "Press Q to quit...")
    stdscr.refresh()
    while True:
        key = stdscr.getch()
        if key in [ord('q'), ord('Q')]:
            break

if __name__ == "__main__":
    curses.wrapper(main)
