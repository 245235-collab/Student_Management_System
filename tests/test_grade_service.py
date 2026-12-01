"""Unit tests for grade calculation covering normal, boundary, and invalid values."""

import unittest

from app.services import calculate_grade


class TestCalculateGrade(unittest.TestCase):
    """Test cases for calculate_grade with thresholds: A>=85, B>=70, C>=60, D>=50, F<50."""

    def test_normal_marks(self) -> None:
        self.assertEqual(calculate_grade(92), "A")
        self.assertEqual(calculate_grade(78), "B")
        self.assertEqual(calculate_grade(64), "C")
        self.assertEqual(calculate_grade(55), "D")
        self.assertEqual(calculate_grade(32), "F")

    def test_boundary_marks(self) -> None:
        self.assertEqual(calculate_grade(100), "A")
        self.assertEqual(calculate_grade(85), "A")
        self.assertEqual(calculate_grade(84.9), "B")
        self.assertEqual(calculate_grade(70), "B")
        self.assertEqual(calculate_grade(69.9), "C")
        self.assertEqual(calculate_grade(60), "C")
        self.assertEqual(calculate_grade(59.9), "D")
        self.assertEqual(calculate_grade(50), "D")
        self.assertEqual(calculate_grade(49.9), "F")
        self.assertEqual(calculate_grade(0), "F")

    def test_invalid_marks(self) -> None:
        for invalid in (-1, -0.1, 100.1, 120, True, False, "85", None):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    calculate_grade(invalid)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
