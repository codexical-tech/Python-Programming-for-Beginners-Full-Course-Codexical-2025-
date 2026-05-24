import unittest
import string_utils

class TestStringUtilsRegression(unittest.TestCase):

    def test_upper(self):
        self.assertEqual(string_utils.to_upper("hello"), "HELLO")

    def test_lower(self):
        self.assertEqual(string_utils.to_lower("HELLO"), "hello")

    def test_length(self):
        self.assertEqual(string_utils.get_length("hello"), 5)

    def test_reverse(self):
        self.assertEqual(string_utils.reverse_string("abc"), "cba")

    # New Test 1
    def test_is_upper(self):
        self.assertTrue(string_utils.check_is_upper("HELLO"))
        self.assertFalse(string_utils.check_is_upper("Hello"))

    # New Test 2
    def test_capitalize_words(self):
        self.assertEqual(string_utils.capitalize_words("hello world"), "Hello World")
