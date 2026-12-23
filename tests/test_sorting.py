import unittest

from calc.sorting import METHODS

CASES = [
    [3, 1, 2, 2, 1],
    [5],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [9, 9, 9, 9],
    [-100, 100, 0, -100, 100],
]


class SortingTests(unittest.TestCase):
    def test_all_methods_both_directions(self):
        for name, method in METHODS.items():
            for descending in (False, True):
                for original in CASES:
                    with self.subTest(method=name, descending=descending, original=original):
                        values = original[:]
                        result = method(values, descending)
                        self.assertIsNone(result)
                        self.assertEqual(values, sorted(original, reverse=descending))


if __name__ == "__main__":
    unittest.main()
