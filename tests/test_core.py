"""Unit tests for SecureKit's pure-logic helpers.

These tests exercise the cipher and encoding logic without creating any
Tkinter widgets, so they run headless in CI.
"""

import base64
import binascii
import unittest

from modules.cipher_tools import CipherToolsFrame


class CaesarCipherTests(unittest.TestCase):
    def test_basic_shift(self):
        self.assertEqual(CipherToolsFrame._caesar("ABC", 3), "DEF")
        self.assertEqual(CipherToolsFrame._caesar("xyz", 3), "abc")

    def test_wraps_and_preserves_non_alpha(self):
        self.assertEqual(CipherToolsFrame._caesar("Hello, World!", 5), "Mjqqt, Btwqi!")

    def test_round_trip(self):
        text = "The quick brown fox."
        encrypted = CipherToolsFrame._caesar(text, 13)
        decrypted = CipherToolsFrame._caesar(encrypted, -13)
        self.assertEqual(decrypted, text)


class VigenereCipherTests(unittest.TestCase):
    def test_known_vector(self):
        # Classic example: ATTACKATDAWN with key LEMON -> LXFOPVEFRNHR
        self.assertEqual(
            CipherToolsFrame._vigenere("ATTACKATDAWN", "LEMON"), "LXFOPVEFRNHR"
        )

    def test_round_trip(self):
        text = "Secret Message 123"
        enc = CipherToolsFrame._vigenere(text, "KEY")
        dec = CipherToolsFrame._vigenere(enc, "KEY", decrypt=True)
        self.assertEqual(dec, text)

    def test_empty_keyword_raises(self):
        with self.assertRaises(ValueError):
            CipherToolsFrame._vigenere("text", "1234")


class EncodingRoundTripTests(unittest.TestCase):
    """Sanity-checks the stdlib codecs the Encoder tab relies on."""

    def test_base64(self):
        data = b"SecureKit"
        self.assertEqual(base64.b64decode(base64.b64encode(data)), data)

    def test_hex(self):
        data = b"hello"
        self.assertEqual(binascii.unhexlify(binascii.hexlify(data)), data)


if __name__ == "__main__":
    unittest.main()
