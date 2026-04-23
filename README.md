# Sudoku CLI

Simple command-line Sudoku game and tests.

What this is
- A tiny CLI Sudoku program: `app.py`.
- Unit tests for the game logic: `test_app.py`.

Quick start (Windows / Linux)

1. Make sure you have Python 3.8 or newer installed.
2. From this folder run the game:

```bash
python c:/Users/ravit/Documents/minesweeper_app/app.py
```

Run the tests:

```bash
python -m unittest discover -s c:/Users/ravit/Documents/minesweeper_app -p "test_*.py"
```

How to play
- The grid uses rows A–I and columns 1–9.
- Commands:
	- `A3 4` — place number 4 at row A, column 3.
	- `C5 clear` — clear the cell at C5 (if not a pre-filled clue).
	- `hint` — reveal one correct cell (it becomes locked).
	- `check` — validate the grid for rule violations.
	- `quit` — exit the game.

Design and assumptions
- The app uses a single hard-coded puzzle and its known solution.
- Prefilled clues are immutable; hints are locked so they cannot be changed.
- `check()` reports the first rule violation it finds (row, column, or 3×3 block).
- `is_complete()` considers the puzzle complete only when the grid matches the known solution.

Files
- `app.py` — game implementation and CLI loop.
- `test_app.py` — unit tests verifying core behaviors.

Notes / next steps
- The project is intentionally small. Possible improvements:
	- Add a puzzle generator instead of a hard-coded puzzle.
	- Improve command parsing and input forgiveness.
	- Add more helpful messages and a retry/play-again loop.

If you want, I can add any of the improvements above or run the tests here and report results.