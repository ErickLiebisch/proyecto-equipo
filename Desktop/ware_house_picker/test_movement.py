import unittest
from movement import move_picker

class TestPickerMovement(unittest.TestCase):

    def setUp(self):
        self.rows = 8
        self.cols = 10
        self.racks = {(2, 1), (3, 1)}

    def test_move_up(self):
        self.assertEqual(
            move_picker(3, 5, "UP", self.rows, self.cols, self.racks),
            (2, 5)
        )

    def test_move_down(self):
        self.assertEqual(
            move_picker(3, 5, "DOWN", self.rows, self.cols, self.racks),
            (4, 5)
        )

    def test_move_left_blocked_by_wall(self):
        self.assertEqual(
            move_picker(3, 0, "LEFT", self.rows, self.cols, self.racks),
            (3, 0)
        )

    def test_move_into_rack_blocked(self):
        self.assertEqual(
            move_picker(3, 0, "RIGHT", self.rows, self.cols, self.racks),
            (3, 0)
        )

    def test_move_right(self):
        self.assertEqual(
            move_picker(3, 5, "RIGHT", self.rows, self.cols, self.racks),
            (3, 6)
        )

if __name__ == "__main__":
    unittest.main()
