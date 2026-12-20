import unittest
from chapters.day import Day

class DayTests(unittest.TestCase):
    def test_balanced_day(self):
        d=Day()
        for action in ("breakfast","work","work","message","rest","walk"):
            d.act(action)
        d.finish()
        self.assertTrue(d.mastered)

    def test_deadline(self):
        d=Day()
        for _ in range(4): d.act("scroll")
        self.assertFalse(d.available("work"))
        self.assertFalse(d.delivered)

    def test_no_double_friend(self):
        d=Day(); d.act("message")
        self.assertFalse(d.available("friend"))
        with self.assertRaises(ValueError): d.act("message")

    def test_bounds(self):
        d=Day()
        for _ in range(6): d.act("rest")
        self.assertEqual(d.energy,10)
        self.assertEqual(d.health,10)
        self.assertTrue(d.finished)
        self.assertFalse(d.available("rest"))

    def test_clock(self):
        d=Day(); d.act("breakfast")
        self.assertEqual(d.clock,"08:30")
        d.finish()
        self.assertEqual(d.clock,"14:00")
