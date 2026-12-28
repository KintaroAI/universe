"""Independent short-history check for the exact boundary recurrence."""
from fractions import Fraction
from itertools import product
import unittest

from beginning import passage


class FirstPassage(unittest.TestCase):
    def test_all_short_histories(self):
        for start, repair, percent in product((1, 2), (False, True), (50, 80, 95)):
            times = []
            for history in product((-1, 1), repeat=8):
                size = start
                for step, direction in enumerate(history, 1):
                    if size == 1 and not repair:
                        break
                    size = max(1, size + direction)
                    if size == 5:
                        up = history.count(1)
                        weight = percent**up * (100-percent)**(len(history)-up)
                        times.append((step, Fraction(weight, 100**len(history))))
                        break
            prob = sum(w for _, w in times)
            mean = sum(w*t for t, w in times)/prob if prob else None
            var = sum(w*(t-mean)**2 for t, w in times)/prob if prob else None
            self.assertEqual(passage(start, percent, repair, 5, 8), (prob, mean, var))
