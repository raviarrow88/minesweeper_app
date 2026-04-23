import unittest
from app import SudokuGame

class TestSudokuGame(unittest.TestCase):
    def setUp(self):
        self.game = SudokuGame()

    def test_initial_prefilled_count(self):
        count = sum(1 for r in range(9) for c in range(9) if self.game.prefilled[r][c])
        self.assertEqual(count, 30)

    def test_place_on_prefilled_raises(self):
        with self.assertRaises(ValueError):
            self.game.place('A1', 6)

    def test_place_and_clear(self):
        # A3 is empty in initial puzzle
        self.game.place('A3', 4)
        r,c = self.game._coord_to_index('A3')
        self.assertEqual(self.game.grid[r][c], 4)
        # clear it
        self.game.clear('A3')
        self.assertEqual(self.game.grid[r][c], 0)

    def test_hint_locks_cell(self):
        coord, val = self.game.hint()
        r,c = self.game._coord_to_index(coord)
        # value matches solution
        self.assertEqual(self.game.grid[r][c], self.game.solution[r][c])
        # cell marked prefilled after hint
        self.assertTrue(self.game.prefilled[r][c])

    def test_check_detection_row(self):
        # put a duplicate in row A: A1 is 5, try to set A3 to 5
        self.game.place('A3', 5)
        err = self.game.check()
        self.assertIsNotNone(err)
        self.assertIn('Row', err)

    def test_check_detection_column(self):
        # put a duplicate in column 1: A1 is 5, C1 set to 5
        self.game.place('C1', 5)
        err = self.game.check()
        self.assertIsNotNone(err)
        self.assertIn('Column', err)

    def test_check_detection_subgrid(self):
        # place a duplicate in subgrid: B2 currently empty, put 8 (C3 is 8)
        # B2 is in the same 3x3 block as C3 but a different column/row (no column or row conflict)
        self.game.place('B2', 8)
        err = self.game.check()
        self.assertIsNotNone(err)
        self.assertIn('3x3', err)

    def test_is_complete_and_solution(self):
        # Fill the grid with the known solution and check completion
        self.game.grid = [row[:] for row in self.game.solution]
        self.assertTrue(self.game.is_complete())

if __name__ == '__main__':
    unittest.main()
