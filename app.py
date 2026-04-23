import random
import string
import sys
from typing import List, Tuple, Optional

ROWS = "ABCDEFGHI"
COLS = "123456789"

class SudokuGame:
    def __init__(self):
        # Initial puzzle from the prompt (30 pre-filled numbers)
        # '_' or 0 represents empty
        self.initial = [
            [5,3,0,0,7,0,0,0,0],
            [6,0,0,1,9,5,0,0,0],
            [0,9,8,0,0,0,0,6,0],
            [8,0,0,0,6,0,0,0,3],
            [4,0,0,8,0,3,0,0,1],
            [7,0,0,0,2,0,0,0,6],
            [0,6,0,0,0,0,2,8,0],
            [0,0,0,4,1,9,0,0,5],
            [0,0,0,0,8,0,0,7,9],
        ]
        # Known solution from the prompt
        self.solution = [
            [5,3,4,6,7,8,9,1,2],
            [6,7,2,1,9,5,3,4,8],
            [1,9,8,3,4,2,5,6,7],
            [8,5,9,7,6,1,4,2,3],
            [4,2,6,8,5,3,7,9,1],
            [7,1,3,9,2,4,8,5,6],
            [9,6,1,5,3,7,2,8,4],
            [2,8,7,4,1,9,6,3,5],
            [3,4,5,2,8,6,1,7,9],
        ]
        # Current grid starts as a deep copy of initial
        self.grid = [row[:] for row in self.initial]
        # prefilled mask: True for cells that are immutable (initial clues and locked hints)
        self.prefilled = [[(cell != 0) for cell in row] for row in self.initial]

    def display_grid(self) -> str:
        lines = []
        lines.append("    " + " ".join(COLS))
        for r, row_label in enumerate(ROWS):
            row_vals = []
            for c in range(9):
                v = self.grid[r][c]
                row_vals.append(str(v) if v != 0 else "_")
            lines.append(f"  {row_label} " + " ".join(row_vals))
        return "\n".join(lines)

    def _coord_to_index(self, coord: str) -> Tuple[int,int]:
        coord = coord.strip().upper()
        if len(coord) < 2:
            raise ValueError("Invalid cell coordinate")
        row_char = coord[0]
        col_char = coord[1:]
        if row_char not in ROWS:
            raise ValueError("Row must be A-I")
        if col_char not in COLS:
            raise ValueError("Column must be 1-9")
        r = ROWS.index(row_char)
        c = COLS.index(col_char)
        return r,c

    def place(self, coord: str, value: int) -> None:
        r,c = self._coord_to_index(coord)
        if self.prefilled[r][c]:
            raise ValueError(f"Invalid move. {coord.upper()} is pre-filled.")
        if not (1 <= value <= 9):
            raise ValueError("Number must be between 1 and 9.")
        self.grid[r][c] = value

    def clear(self, coord: str) -> None:
        r,c = self._coord_to_index(coord)
        if self.prefilled[r][c]:
            raise ValueError(f"Invalid move. {coord.upper()} is pre-filled.")
        self.grid[r][c] = 0

    def hint(self) -> Tuple[str,int]:
        # Find an empty cell and fill it with the correct solution value
        empties = [(r,c) for r in range(9) for c in range(9) if self.grid[r][c] == 0]
        if not empties:
            raise ValueError("No empty cells for hint.")
        r,c = random.choice(empties)
        val = self.solution[r][c]
        self.grid[r][c] = val
        # Lock this cell as prefilled so the user can't overwrite the hint
        self.prefilled[r][c] = True
        coord = f"{ROWS[r]}{COLS[c]}"
        return coord, val

    def check(self) -> Optional[str]:
        # Check rows
        for r in range(9):
            seen = {}
            for c in range(9):
                v = self.grid[r][c]
                if v == 0: continue
                if v in seen:
                    return f"Number {v} already exists in Row {ROWS[r]}."
                seen[v] = True
        # Check columns
        for c in range(9):
            seen = {}
            for r in range(9):
                v = self.grid[r][c]
                if v == 0: continue
                if v in seen:
                    return f"Number {v} already exists in Column {c+1}."
                seen[v] = True
        # Check 3x3 subgrids
        for br in range(3):
            for bc in range(3):
                seen = {}
                for r in range(br*3, br*3+3):
                    for c in range(bc*3, bc*3+3):
                        v = self.grid[r][c]
                        if v == 0: continue
                        if v in seen:
                            return f"Number {v} already exists in the same 3x3 subgrid."
                        seen[v] = True
        return None

    def is_complete(self) -> bool:
        for r in range(9):
            for c in range(9):
                if self.grid[r][c] == 0:
                    return False
        # Optionally verify it's the known solution
        return self.grid == self.solution

    def parse_and_apply(self, command: str) -> Tuple[bool, str]:
        # Returns (accepted, message)
        command = command.strip()
        if not command:
            return False, "Empty command"
        parts = command.split()
        if parts[0].lower() == 'hint':
            coord, val = self.hint()
            return True, f"Hint: Cell {coord} = {val}"
        if parts[0].lower() == 'check':
            err = self.check()
            if err:
                return False, err
            return True, "No rule violations detected."
        if parts[0].lower() == 'quit':
            return True, "quit"
        # Expect a coord and a second token (value or clear)
        if len(parts) < 2:
            return False, "Invalid command format. Use e.g., A3 4 or C5 clear."
        coord = parts[0]
        action = parts[1].lower()
        try:
            if action == 'clear':
                self.clear(coord)
                return True, "Cell cleared."
            else:
                try:
                    val = int(action)
                except ValueError:
                    return False, "Second token must be a number 1-9 or 'clear'."
                self.place(coord, val)
                # After placing, check for completion
                if self.is_complete():
                    return True, "complete"
                return True, "Move accepted."
        except ValueError as ve:
            return False, str(ve)


def start_game():
    game = SudokuGame()
    print("Welcome to Sudoku!\n")
    print("Here is your puzzle:\n")
    print(game.display_grid())
    print('\nEnter command (e.g., A3 4, C5 clear, hint, check, quit):')
    while True:
        try:
            cmd = input().strip()
        except (EOFError, KeyboardInterrupt):
            print('\nGoodbye!')
            return
        accepted, msg = game.parse_and_apply(cmd)
        if msg == "quit":
            print("Goodbye!")
            return
        if accepted and msg == "complete":
            print("Move accepted.\n")
            print("Current grid:\n")
            print(game.display_grid())
            print("\nYou have successfully completed the Sudoku puzzle!\n")
            print("Press Enter to exit.")
            input()
            return
        if accepted:
            print(msg)
        else:
            print("Invalid move." if "pre-filled" in msg else msg)
        print()
        print("Current grid:\n")
        print(game.display_grid())
        print('\nEnter command (e.g., A3 4, C5 clear, hint, check, quit):')

if __name__ == '__main__':
    start_game()
