"""Fixed basket arithmetic. Feed both periods in the same integer units."""
from fractions import Fraction
import unittest


def level(base, current):
    """Return an exact level, or None if a matched observation is absent."""
    if len(base) != 20:
        raise ValueError("Expected 20 base packs")
    if any(type(v) is not int or v <= 0 for v in base.values()):
        raise ValueError("Base requires positive integer amounts")
    if base.keys() != current.keys() or None in current.values():
        return None
    if any(type(v) is not int or v <= 0 for v in current.values()):
        raise ValueError("Mark unavailable observations with None")
    return Fraction(100 * sum(current.values()), sum(base.values()))


class Examples(unittest.TestCase):
    base = dict.fromkeys(range(20), 5)

    def test_movement(self):
        self.assertEqual(level(self.base, self.base), 100)
        self.assertEqual(level(self.base, {**self.base, 0: 4}), 99)
        self.assertEqual(level(self.base, {**self.base, 0: 7}), 102)

    def test_mismatched_or_missing(self):
        self.assertIsNone(level(self.base, dict.fromkeys(range(1, 21), 5)))
        self.assertIsNone(level(self.base, {**self.base, 3: None}))
        self.assertIsNone(level(self.base, {0: 5}))
        with self.assertRaises(ValueError):
            level(self.base, {**self.base, 3: 0})


if __name__ == "__main__":
    unittest.main()
