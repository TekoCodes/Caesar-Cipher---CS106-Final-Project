import unittest
import time
from caesar import encrypt, decrypt, is_valid_message, is_valid_key


class TestCaesar(unittest.TestCase):

    def test_encrypt_hello(self):
        self.assertEqual(encrypt("HELLO", 3), "KHOOR")

    def test_encrypt_abc(self):
        self.assertEqual(encrypt("ABC", 3), "DEF")

    def test_wrap_around(self):
        self.assertEqual(encrypt("XYZ", 3), "ABC")

    def test_lowercase(self):
        self.assertEqual(encrypt("hello", 3), "khoor")

    def test_mixed_case(self):
        self.assertEqual(encrypt("HeLLo", 1), "IfMMp")

    def test_spaces_numbers_symbols_unchanged(self):
        self.assertEqual(encrypt("Hi 123 !?", 2), "Jk 123 !?")

    def test_decrypt(self):
        self.assertEqual(decrypt("KHOOR", 3), "HELLO")

    def test_encrypt_then_decrypt(self):
        msg = "Software Engineering CS106, Fall 2026!"
        for key in range(1, 26):
            self.assertEqual(decrypt(encrypt(msg, key), key), msg)

    def test_empty_message(self):
        self.assertFalse(is_valid_message(""))
        self.assertFalse(is_valid_message("   "))
        self.assertTrue(is_valid_message("hi"))

    def test_valid_keys(self):
        self.assertTrue(is_valid_key("1"))
        self.assertTrue(is_valid_key("25"))
        self.assertTrue(is_valid_key("13"))

    def test_invalid_keys(self):
        self.assertFalse(is_valid_key("0"))
        self.assertFalse(is_valid_key("-5"))
        self.assertFalse(is_valid_key("26"))
        self.assertFalse(is_valid_key("abc"))
        self.assertFalse(is_valid_key("3.5"))
        self.assertFalse(is_valid_key(""))

    def test_long_message_speed(self):
        msg = "Hello World " * 100000
        start = time.time()
        encrypt(msg, 5)
        self.assertLess(time.time() - start, 10)


if __name__ == "__main__":
    unittest.main()
