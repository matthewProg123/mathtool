import unittest

from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):
    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original[:]
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(sorted(values), sorted(original))

    def test_empty(self):
        values = []
        self.assertIsNone(shuffle(values, seed=1))
        self.assertEqual(values, [])

    def test_single(self):
        values = [8]
        shuffle(values, seed=1)
        self.assertEqual(values, [8])

    def test_equal_values(self):
        values = [3, 3, 3, 3]
        shuffle(values, seed=1)
        self.assertEqual(values, [3, 3, 3, 3])

    def test_with_duplicates(self):
        original = [1, 1, 2, 2, 2, 3]
        values = original[:]
        shuffle(values, seed=5)
        self.assertEqual(len(values), len(original))
        self.assertEqual(sorted(values), sorted(original))

    def test_reproducible(self):
        original = [1, 2, 3, 4, 5, 6, 7, 8]
        first = original[:]
        second = original[:]
        shuffle(first, seed=10)
        shuffle(second, seed=10)
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
