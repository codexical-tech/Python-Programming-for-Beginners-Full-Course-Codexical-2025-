import unittest
import marks

class TestMarksRegression(unittest.TestCase):

    def test_total(self):
        self.assertEqual(marks.total_marks(30, 40, 50), 120)

    def test_average(self):
        self.assertEqual(marks.average_marks(30, 40, 50), 40)

    def test_grade(self):
        avg = marks.average_marks(80, 40, 60)
        self.assertEqual(marks.calculate_grade(avg), "B")

    # New Feature Test 1
    def test_highest_mark(self):
        self.assertEqual(marks.highest_mark(10, 50, 30), 50)

    # New Feature Test 2
    def test_is_pass(self):
        self.assertTrue(marks.is_pass(45))
        self.assertFalse(marks.is_pass(35))
