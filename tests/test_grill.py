import unittest
from io import StringIO
from unittest.mock import patch

from src import grill


class ReleaseTests(unittest.TestCase):
    def test_valid_batch(self):
        with patch.multiple(grill, MARINADE_COVERAGE=100, RAW_SPOTS=0, HIDDEN_TRANSACTIONS=0):
            with patch("sys.stdout", new_callable=StringIO) as output:
                grill.check_release()
            self.assertIn("OK:", output.getvalue())

    def test_hungry_andrey_cannot_hide_a_serving(self):
        with patch.object(grill, "HIDDEN_TRANSACTIONS", 1):
            with self.assertRaisesRegex(AssertionError, "скрытая транзакция"):
                grill.check_release()

    def test_incomplete_marinade_blocks_release(self):
        with patch.object(grill, "MARINADE_COVERAGE", 99):
            with self.assertRaisesRegex(AssertionError, "Маринад"):
                grill.check_release()

    def test_raw_spot_blocks_release(self):
        with patch.object(grill, "RAW_SPOTS", 1):
            with self.assertRaisesRegex(AssertionError, "сырые участки"):
                grill.check_release()
