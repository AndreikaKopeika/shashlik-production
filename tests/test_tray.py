import unittest
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

from src.tray import Tray


class TrayTests(unittest.TestCase):
    def test_hungry_andrey_cannot_overdraw(self):
        tray = Tray(3)
        self.assertFalse(tray.take(4))
        self.assertEqual(tray.remaining, 3)
        self.assertTrue(tray.take(3))
        self.assertFalse(tray.take())
        self.assertEqual(tray.remaining, 0)

    def test_invalid_counts_cannot_inflate_stock(self):
        with self.assertRaises(ValueError):
            Tray(-1)
        tray = Tray(1)
        for amount in (0, -1, 0.5, True):
            with self.assertRaises(ValueError):
                tray.take(amount)
        self.assertEqual(tray.remaining, 1)

    def test_only_one_guest_gets_last_piece(self):
        tray = Tray(1)
        guests = ["Андрей", "DanSkor"] + [f"Гость {i}" for i in range(30)]
        start = Barrier(len(guests), timeout=10)

        def claim(guest):
            start.wait()
            return guest if tray.take() else None

        with ThreadPoolExecutor(max_workers=len(guests)) as pool:
            winners = [name for name in pool.map(claim, guests) if name]
        self.assertEqual(len(winners), 1)
        self.assertEqual(tray.remaining, 0)
