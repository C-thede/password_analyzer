import unittest
from analyzer import PasswordAnalyzer
from validator import validate_password

class TestPasswordAnalzyer(unittest.TestCase):
    
    def setUp(self):
        self.result = PasswordAnalyzer("Test@123456").check()

    def test_score_in_range(self):
        self.assertGreaterEqual(self.result["total_score"], 0)
        self.assertLessEqual(self.result["total_score"], 100)
    
    def test_strength_label_valid(self):
        self.assertIn(self.result["strength_label"],
                  ["Very weak", "Weak", "Acceptable", "Strong", "Very strong"])

    def test_weak_password(self):
        result = PasswordAnalyzer("password").check()
        self.assertGreater(result["pattern_penalty"], 0)
    
    def test_timestamp(self):
        self.assertIsNotNone(self.result["timestamp"])
    
class TestValidator(unittest.TestCase):
    def test_valid_input(self):
        self.assertTrue(validate_password("Hello@123")[0])
    
    def test_invalid_input(self):
        self.assertFalse(validate_password("")[0])
        self.assertFalse(validate_password(12345)[0])

if __name__ == "__main__":
    unittest.main()