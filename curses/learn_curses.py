import curses
import time

amount = 1

def main(stdscr: curses.window):
    stdscr.keypad(True)
    y, x = 5, 5
    label = ">" * amount
    direction = curses.KEY_RIGHT
    stdscr.nodelay(True)
    while True:
        stdscr.clear()
        stdscr.addstr(y, x, label)
        stdscr.refresh()
        key = stdscr.getch()
        rows, cols = stdscr.getmaxyx()
        if direction == curses.KEY_UP:
            y = max(0, y - 1)
        elif direction == curses.KEY_DOWN:
            y = min(rows - 1, y + 1)
        elif direction == curses.KEY_LEFT:
            x = max(0, x - 1)
        elif direction == curses.KEY_RIGHT:
            x = min(cols - len(label) - 1, x + 1)

        if key == curses.KEY_UP:
            direction = curses.KEY_UP
            label = "^" * amount
        elif key == curses.KEY_DOWN:
            direction = curses.KEY_DOWN
            label = "v" * amount
        elif key == curses.KEY_LEFT:
            direction = curses.KEY_LEFT
            label = "<" * amount
        elif key == curses.KEY_RIGHT:
            direction = curses.KEY_RIGHT
            label = ">" * amount

        elif key == ord("q"):
            break

        # time.sleep(0.05)
        stdscr.timeout(50)
curses.wrapper(main)