import unittest
from engine import Run, unlocked

class EngineTests(unittest.TestCase):
    def test_mastery(self):
        run = Run()
        for choice in (0, 1, 2, 0): run.choose(choice)
        self.assertTrue(run.mastered)
        self.assertEqual(run.score, 8)
        with self.assertRaises(ValueError): run.choose(0)

    def test_low_score(self):
        run = Run()
        for choice in (1, 0, 0, 2): run.choose(choice)
        self.assertFalse(run.mastered)
        self.assertEqual(run.score, 0)

    def test_invalid(self):
        run = Run()
        for choice in (-1, 3, True, '0'):
            with self.assertRaises(ValueError): run.choose(choice)
        self.assertEqual(run.answers, [])

    def test_prerequisites(self):
        self.assertFalse(unlocked('time_management', {'prioritization'}))
        self.assertTrue(unlocked('time_management', {'prioritization', 'time_estimation'}))

    def test_partial(self):
        run = Run()
        run.choose(0)
        self.assertFalse(run.finished)
        self.assertFalse(run.mastered)

if __name__ == '__main__': unittest.main()
