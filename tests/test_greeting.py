import unittest
from greeting import make_greeting

class GreetingTests(unittest.TestCase):
    def test_returns_greeting(self):
        self.assertEqual(make_greeting("Aleem"), "Hello, Aleem!")

    def test_trims_whitespace(self):
        self.assertEqual(make_greeting("  Aleem  "), "Hello, Aleem!")

    def test_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            make_greeting("   ")

if __name__ == "__main__":
    unittest.main()
