import unittest

from src.portions import split_portions


class PortionTests(unittest.TestCase):
    def test_equal_shares_and_remainder(self):
        for pieces, guests, expected in [
            (17, 4, (4, 1)), (12, 4, (3, 0)), (1, 2, (0, 1)), (0, 1, (0, 0))
        ]:
            with self.subTest(pieces=pieces, guests=guests):
                self.assertEqual(split_portions(pieces, guests), expected)

    def test_invalid_counts(self):
        for counts in [(-1, 2), (1, 0), (1, -2)]:
            with self.assertRaises(ValueError):
                split_portions(*counts)
        with self.assertRaises(TypeError):
            split_portions(1.5, 2)
