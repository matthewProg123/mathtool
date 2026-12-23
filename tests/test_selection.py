import unittest

from calc.selection import statistic

SAMPLE = [12, 71, 35, 80, 61, 50, 87, 11, 20]


class StatisticTests(unittest.TestCase):
    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(statistic(values, 2, seed=1), 2)

    def test_invalid_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 0)

    def test_sample_ranks(self):
        for k, expected in ((1, 11), (4, 35), (9, 87)):
            with self.subTest(k=k):
                self.assertEqual(statistic(SAMPLE[:], k, seed=1), expected)

    def test_single_element(self):
        self.assertEqual(statistic([7], 1), 7)

    def test_small_arrays(self):
        cases = [[3, 1], [2, 9, 4], [4, 3, 2, 1], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1]]
        for original in cases:
            for k in range(1, len(original) + 1):
                with self.subTest(original=original, k=k):
                    values = original[:]
                    self.assertEqual(statistic(values, k, seed=1), sorted(original)[k - 1])

    def test_negative_and_equal(self):
        self.assertEqual(statistic([-5, -1, -9], 1, seed=2), -9)
        self.assertEqual(statistic([4, 4, 4, 4], 3, seed=2), 4)

    def test_invalid_values(self):
        for k in (0, -1, 4, 1.5, True):
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    statistic([1, 2, 3], k)
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_all_ranks(self):
        original = [5, -1, 2, 2]
        expected = sorted(original)
        for k in range(1, len(original) + 1):
            with self.subTest(k=k):
                values = original[:]
                result = statistic(values, k, seed=1)
                self.assertEqual(result, expected[k - 1])
                self.assertEqual(sorted(values), expected)

    def test_several_seeds(self):
        original = [9, 3, 3, 7, -2, 0, 3]
        for seed in (None, 0, 1, 42):
            for k in range(1, len(original) + 1):
                with self.subTest(seed=seed, k=k):
                    self.assertEqual(statistic(original[:], k, seed=seed), sorted(original)[k - 1])


if __name__ == "__main__":
    unittest.main()
