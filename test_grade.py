import unittest
from student import Student

class TestGrade(unittest.TestCase):
    def test_grade_a(self):
        student = Student("Test", 85)
        self.assertEqual(student.calculate_grade(), "A")

if __name__ == "__main__":
    unittest.main()
